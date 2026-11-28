from django.db import migrations, models


def convert_availability(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    products = Product.objects.using(schema_editor.connection.alias)
    if products.exclude(sale_type__in=["DIRECT", "AUCTION"]).exists():
        raise RuntimeError("Legacy products include unknown sale types; review their data first.")
    if products.exclude(status__in=["ACTIVE", "SOLD"]).exists():
        raise RuntimeError(
            "Legacy products include cancelled or unknown statuses; review their "
            "data before converting status to availability."
        )
    products.filter(status="SOLD").update(is_available=False)


def restore_status(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    products = Product.objects.using(schema_editor.connection.alias)
    products.filter(is_available=True).update(status="ACTIVE")
    products.filter(is_available=False).update(status="SOLD")


class Migration(migrations.Migration):
    dependencies = [("catalog", "0002_product")]

    operations = [
        migrations.RenameField(model_name="product", old_name="base_price", new_name="price"),
        migrations.AddField(
            model_name="product",
            name="is_available",
            field=models.BooleanField(default=True, verbose_name="در دسترس برای خرید یا مزایده"),
        ),
        migrations.RunPython(convert_availability, restore_status),
        migrations.RemoveField(model_name="product", name="status"),
    ]
