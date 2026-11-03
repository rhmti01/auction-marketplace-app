from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("auctions", "0002_bid")]

    operations = [
        migrations.RenameField(model_name="auction", old_name="start_time", new_name="start_at"),
        migrations.RenameField(model_name="auction", old_name="end_time", new_name="end_at"),
    ]
