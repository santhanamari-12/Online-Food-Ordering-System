
from django.contrib import admin
from .models import Order


class OrderAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'phone', 'total_amount', 'order_date')
    search_fields = ('customer_name', 'phone')
    list_filter = ('order_date',)


admin.site.register(Order, OrderAdmin)
