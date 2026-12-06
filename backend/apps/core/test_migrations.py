from decimal import Decimal

from django.db import IntegrityError, connection, transaction
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase


class LegacyMigrationTests(TransactionTestCase):
    migrate_from = [
        ("accounts", "0001_initial"),
        ("catalog", "0002_product"),
        ("auctions", "0002_bid"),
        ("orders", "0001_initial"),
    ]
    migrate_to = [
        ("accounts", "0002_alter_user_email"),
        ("catalog", "0005_alter_product_seller"),
        ("auctions", "0005_alter_bid_auction_alter_bid_bidder"),
        ("orders", "0004_remove_order_check_direct_order_without_bid_and_more"),
    ]

    def setUp(self):
        super().setUp()
        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_from)
        self.old_apps = executor.loader.project_state(self.migrate_from).apps

    def migrate_forward(self):
        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_to)
        return executor.loader.project_state(self.migrate_to).apps

    def tearDown(self):
        self.migrate_forward()
        super().tearDown()

    def create_user(self, username, email):
        return self.old_apps.get_model("accounts", "User").objects.create(
            username=username, email=email,
        )

    def create_product(self, status):
        seller = self.create_user("legacy_seller", "legacy@example.com")
        return self.old_apps.get_model("catalog", "Product").objects.create(
            seller=seller, title="Legacy", description="Legacy product",
            base_price=Decimal("12.50"), sale_type="DIRECT", status=status,
        )

    def test_sold_product_is_migrated_without_losing_price(self):
        old_product = self.create_product("SOLD")
        apps = self.migrate_forward()
        product = apps.get_model("catalog", "Product").objects.get(pk=old_product.pk)
        self.assertEqual(product.price, Decimal("12.50"))
        self.assertFalse(product.is_available)

    def test_cancelled_product_requires_data_review(self):
        product = self.create_product("CANCELLED")
        with self.assertRaisesRegex(RuntimeError, "cancelled or unknown statuses"):
            self.migrate_forward()
        self.old_apps.get_model("catalog", "Product").objects.filter(pk=product.pk).update(status="ACTIVE")
        apps = self.migrate_forward()
        self.assertTrue(apps.get_model("catalog", "Product").objects.get(pk=product.pk).is_available)

    def test_existing_orders_require_data_review(self):
        product = self.create_product("ACTIVE")
        buyer = self.create_user("legacy_buyer", "buyer@example.com")
        self.old_apps.get_model("orders", "Order").objects.create(
            product=product, buyer=buyer, order_type="DIRECT", status="PENDING",
            final_price=Decimal("12.50"),
        )
        with self.assertRaisesRegex(RuntimeError, "Existing orders use legacy"):
            self.migrate_forward()
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM orders_order")
        self.migrate_forward()

    def test_duplicate_user_emails_require_data_review(self):
        self.create_user("first", "same@example.com")
        duplicate = self.create_user("second", "same@example.com")
        with self.assertRaisesRegex(RuntimeError, "Duplicate user emails"):
            self.migrate_forward()
        self.old_apps.get_model("accounts", "User").objects.filter(pk=duplicate.pk).update(email="second@example.com")
        self.migrate_forward()


class OrderIntegrityMigrationTests(TransactionTestCase):
    migrate_from = [("orders", "0003_remove_order_updated_at_alter_order_amount_and_more")]
    migrate_to = [("orders", "0004_remove_order_check_direct_order_without_bid_and_more")]

    def setUp(self):
        super().setUp()
        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_from)
        self.old_apps = executor.loader.project_state(self.migrate_from).apps

    def tearDown(self):
        Order = self.old_apps.get_model("orders", "Order")
        Order.objects.filter(order_type="AUCTION", winning_bid__isnull=True).delete()
        MigrationExecutor(connection).migrate(self.migrate_to)
        super().tearDown()

    def test_missing_winning_bid_requires_review(self):
        User = self.old_apps.get_model("accounts", "User")
        seller = User.objects.create(username="migration_seller", email="seller@migration.example")
        buyer = User.objects.create(username="migration_buyer", email="buyer@migration.example")
        Product = self.old_apps.get_model("catalog", "Product")
        product = Product.objects.create(seller=seller, title="Auction", description="x", price=10, sale_type="AUCTION")
        Order = self.old_apps.get_model("orders", "Order")
        order = Order.objects.create(product=product, buyer=buyer, order_type="AUCTION", amount=10)
        with self.assertRaisesRegex(RuntimeError, "Existing orders are inconsistent"):
            MigrationExecutor(connection).migrate(self.migrate_to)
        Order.objects.filter(pk=order.pk).delete()
        MigrationExecutor(connection).migrate(self.migrate_to)


class UserIdentityMigrationTests(TransactionTestCase):
    migrate_from = [("accounts", "0002_alter_user_email")]
    migrate_to = [("accounts", "0004_user_check_user_phone_number_format_and_more")]

    def setUp(self):
        super().setUp()
        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_from)
        self.old_apps = executor.loader.project_state(self.migrate_from).apps

    def tearDown(self):
        MigrationExecutor(connection).migrate(self.migrate_to)
        super().tearDown()

    def test_forward_migration_preserves_legacy_null_phone_and_enforces_constraints(self):
        OldUser = self.old_apps.get_model("accounts", "User")
        legacy_user = OldUser.objects.create(
            username="legacy_mig_user",
            email="legacy_mig@example.com",
            phone_number=None,
            password="StrongPassword123!",
        )

        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_to)
        new_apps = executor.loader.project_state(self.migrate_to).apps
        NewUser = new_apps.get_model("accounts", "User")

        preserved = NewUser.objects.get(pk=legacy_user.pk)
        self.assertIsNone(preserved.phone_number)
        self.assertEqual(preserved.email, "legacy_mig@example.com")

        for bad_phone in ("", "123", "۰۹۱۲۰۰۰۰۰۰۱", "0912000000a"):
            with self.subTest(bad_phone=bad_phone):
                with self.assertRaises(IntegrityError), transaction.atomic():
                    NewUser.objects.filter(pk=preserved.pk).update(phone_number=bad_phone)

        with self.assertRaises(IntegrityError), transaction.atomic():
            NewUser.objects.filter(pk=preserved.pk).update(email="UPPER@EXAMPLE.COM")
