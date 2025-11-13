from django.contrib import admin
from django.utils.html import format_html

from electronics_network.models import Network, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "model", "release_date"]
    list_filter = ["release_date"]
    search_fields = ["name", "model"]


@admin.register(Network)
class NetworkAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "email",
        "country",
        "city",
        "level",
        "supplier_link",
        "debt",
        "created_at",
    ]
    list_filter = ["country", "level", "city"]
    search_fields = ["name", "city"]
    actions = ['clear_debt']

    def supplier_link(self, obj):
        """Создание ссылки на Поставщика."""

        if obj.supplier:
            url = f"/admin/electronics_network/network/{obj.supplier.id}/change/"
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "-"

    supplier_link.short_description = "Поставщик"

    def clear_debt(self, request, queryset):
        """Обнуление задолженности перед поставщиком у выбранных объектов."""

        queryset.update(debt=0.00)
        self.message_user(request, "Задолженность обнулена!")

    clear_debt.short_description = "Обнулить задолженность"
