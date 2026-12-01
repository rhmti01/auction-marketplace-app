from django import forms
from django.contrib import admin
from django.core.exceptions import ValidationError

from apps.core.fields import TomanField

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    search_fields = ["name"]
    prepopulated_fields = {"slug": ("name",)}


class ProductAdminForm(forms.ModelForm):
    """Keep admin edits consistent with the Product/Auction invariant.

    An AUCTION product must always have its Auction row.  Creating one from
    the generic admin form would save a half-product, so the admin points the
    operator to the validated seller flow instead.  Existing auction products
    remain editable, but their sale_type cannot be flipped to DIRECT while an
    auction record exists.
    """

    price = TomanField(label="قیمت پایه / فروش مستقیم")

    class Meta:
        model = Product
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()
        sale_type = cleaned_data.get("sale_type")
        has_auction = self.instance.pk is not None and hasattr(self.instance, "auction")

        if self.instance.pk is None:
            if sale_type == Product.SaleType.AUCTION:
                raise ValidationError(
                    "ثبت کالای مزایده‌ای از فرم عمومی ادمین مجاز نیست، زیرا رکورد مزایده "
                    "و زمان‌های شروع/پایان به‌صورت اتمیک ثبت نمی‌شوند. از مسیر "
                    "/catalog/products/create/ (ثبت کالا توسط فروشنده) استفاده کنید."
                )
            return cleaned_data

        if has_auction and sale_type != Product.SaleType.AUCTION:
            raise ValidationError(
                "این کالا رکورد مزایده دارد و تغییر نوع آن به فروش مستقیم مجاز نیست. "
                "برای این کار از مسیر مدیریت مزایده یا مدیر پایگاه داده استفاده کنید."
            )

        if sale_type == Product.SaleType.AUCTION and not has_auction:
            raise ValidationError(
                "این کالا نوع مزایده دارد اما رکورد مزایده برای آن وجود ندارد. "
                "ابتدا از مسیر ثبت کالا یک مزایده کامل ایجاد کنید."
            )
        return cleaned_data


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm
    readonly_fields = ["is_available"]
    list_display = ["title", "seller", "sale_type", "price", "is_available", "created_at"]
    list_filter = ["sale_type", "is_available", "category", "created_at"]
    search_fields = ["title", "description", "seller__username"]
