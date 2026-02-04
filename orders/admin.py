from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'flavor', 'quantity', 'price', 'size', 'get_subtotal']
    
    def get_subtotal(self, obj):
        return f"₦{obj.get_subtotal()}"
    get_subtotal.short_description = 'Subtotal'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_name', 'phone_number', 'delivery_date', 'get_total', 'created_at']
    list_filter = ['delivery_date', 'created_at']
    search_fields = ['customer_name', 'phone_number', 'address']
    readonly_fields = ['created_at', 'get_total']
    inlines = [OrderItemInline]
    
    def get_total(self, obj):
        return f"₦{obj.get_total()}"
    get_total.short_description = 'Total Amount'
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('customer_name', 'phone_number', 'address')
        }),
        ('Delivery Details', {
            'fields': ('delivery_date', 'notes')
        }),
        ('Order Information', {
            'fields': ('created_at', 'get_total')
        }),
    )