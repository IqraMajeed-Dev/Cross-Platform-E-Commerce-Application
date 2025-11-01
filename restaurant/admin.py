# from django.contrib import admin
# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem

# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ['name', 'id']
#     search_fields = ['name']

# @admin.register(FoodItem)
# class FoodItemAdmin(admin.ModelAdmin):
#     list_display = ['name', 'price', 'category', 'id']
#     list_filter = ['category']
#     search_fields = ['name', 'description']

# @admin.register(Customer)
# class CustomerAdmin(admin.ModelAdmin):
#     list_display = ['user', 'phone', 'id']
#     search_fields = ['user__username', 'phone']

# @admin.register(Cart)
# class CartAdmin(admin.ModelAdmin):
#     list_display = ['customer', 'created_at', 'updated_at', 'id']
#     search_fields = ['customer__user__username']

# @admin.register(CartItem)
# class CartItemAdmin(admin.ModelAdmin):
#     list_display = ['cart', 'food_item', 'quantity', 'id']
#     list_filter = ['cart']

# @admin.register(Order)
# class OrderAdmin(admin.ModelAdmin):
#     list_display = ['id', 'customer', 'total_price', 'status', 'created_at']
#     list_filter = ['status', 'created_at']
#     search_fields = ['customer__user__username']

# @admin.register(OrderItem)
# class OrderItemAdmin(admin.ModelAdmin):
#     list_display = ['order', 'food_item', 'quantity', 'price', 'id']
#     list_filter = ['order']



from django.contrib import admin
from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem

# =====================
# Category
# =====================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'id']
    search_fields = ['name']


# =====================
# Food Items
# =====================
@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'id']
    list_filter = ['category']
    search_fields = ['name', 'description']


# =====================
# Customer
# =====================
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'id']
    search_fields = ['user__username', 'phone']


# =====================
# Cart
# =====================
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['customer', 'created_at', 'updated_at', 'id']
    search_fields = ['customer__user__username']


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'food_item', 'quantity', 'id']
    list_filter = ['cart']


# =====================
# Orders
# =====================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'total_price', 'payment_method', 'status', 'created_at']
    list_filter = ['payment_method', 'status', 'created_at']
    search_fields = ['customer__user__username']
    inlines = [OrderItemInline]

    actions = ['mark_as_confirmed', 'mark_as_preparing', 'mark_as_out_for_delivery', 'mark_as_delivered', 'mark_as_cancelled']

    def mark_as_confirmed(self, request, queryset):
        queryset.update(status='confirmed')
    mark_as_confirmed.short_description = "Mark selected orders as Confirmed"

    def mark_as_preparing(self, request, queryset):
        queryset.update(status='preparing')
    mark_as_preparing.short_description = "Mark selected orders as Preparing"

    def mark_as_out_for_delivery(self, request, queryset):
        queryset.update(status='out_for_delivery')
    mark_as_out_for_delivery.short_description = "Mark selected orders as Out for Delivery"

    def mark_as_delivered(self, request, queryset):
        queryset.update(status='delivered')
    mark_as_delivered.short_description = "Mark selected orders as Delivered"

    def mark_as_cancelled(self, request, queryset):
        queryset.update(status='cancelled')
    mark_as_cancelled.short_description = "Mark selected orders as Cancelled"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'food_item', 'quantity', 'price', 'id']
    list_filter = ['order']
