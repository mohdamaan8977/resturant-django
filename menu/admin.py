from django.contrib import admin
from .models import MenuItem, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('item_name', 'price', 'qty', 'line_total')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'subtotal', 'coupon_code', 'discount', 'gst', 'total', 'created_at')
    inlines = [OrderItemInline]


admin.site.register(MenuItem)