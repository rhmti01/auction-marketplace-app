from django.db import migrations


def require_empty_orders(apps, schema_editor):
    Order = apps.get_model("orders", "Order")
    if Order.objects.using(schema_editor.connection.alias).exists():
        raise RuntimeError(
            "Existing orders use legacy payment and cancellation statuses; "
            "review and migrate their data before changing the order schema."
        )


class Migration(migrations.Migration):
    dependencies = [
        ("orders", "0001_initial"),
        ("catalog", "0003_price_and_availability"),
        ("auctions", "0003_rename_auction_times"),
    ]

    operations = [
        migrations.RenameField(model_name="order", old_name="final_price", new_name="amount"),
        migrations.RunPython(require_empty_orders, require_empty_orders),
    ]
