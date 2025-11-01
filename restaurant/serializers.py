# from rest_framework import serializers
# from django.contrib.auth.models import User
# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['id', 'username', 'email', 'first_name', 'last_name']

# class CategorySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Category
#         fields = '__all__'

# class FoodItemSerializer(serializers.ModelSerializer):
#     category_name = serializers.CharField(source='category.name', read_only=True)
    
#     class Meta:
#         model = FoodItem
#         fields = '__all__'

# class CustomerSerializer(serializers.ModelSerializer):
#     user = UserSerializer(read_only=True)
    
#     class Meta:
#         model = Customer
#         fields = '__all__'

# class CartItemSerializer(serializers.ModelSerializer):
#     food_item = FoodItemSerializer(read_only=True)
#     total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
#     class Meta:
#         model = CartItem
#         fields = ['id', 'food_item', 'quantity', 'total_price']

# class CartSerializer(serializers.ModelSerializer):
#     items = CartItemSerializer(many=True, read_only=True)
#     total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
#     class Meta:
#         model = Cart
#         fields = ['id', 'items', 'total_price', 'created_at', 'updated_at']

# class OrderItemSerializer(serializers.ModelSerializer):
#     food_item = FoodItemSerializer(read_only=True)
#     total_price = serializers.SerializerMethodField()
    
#     class Meta:
#         model = OrderItem
#         fields = ['id', 'food_item', 'quantity', 'price', 'total_price']
    
#     def get_total_price(self, obj):
#         return obj.quantity * obj.price

# class OrderSerializer(serializers.ModelSerializer):
#     order_items = OrderItemSerializer(many=True, read_only=True)
#     customer_name = serializers.CharField(source='customer.user.username', read_only=True)
    
#     class Meta:
#         model = Order
#         fields = '__all__'

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)
    
#     class Meta:
#         model = User
#         fields = ['username', 'email', 'password', 'first_name', 'last_name']
    
#     def create(self, validated_data):
#         user = User.objects.create_user(
#             username=validated_data['username'],
#             email=validated_data['email'],
#             password=validated_data['password'],
#             first_name=validated_data.get('first_name', ''),
#             last_name=validated_data.get('last_name', '')
#         )
#         return user



from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'image']

class FoodItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    class Meta:
        model = FoodItem
        fields = ['id', 'name', 'price', 'description', 'image', 'category']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user

class CustomerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Customer
        fields = ['id', 'user', 'phone', 'address']

class CartItemSerializer(serializers.ModelSerializer):
    food_item = FoodItemSerializer(read_only=True)
    food_item_id = serializers.IntegerField(write_only=True, required=False)
    class Meta:
        model = CartItem
        fields = ['id', 'food_item', 'food_item_id', 'quantity', 'total_price']

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    class Meta:
        model = Cart
        fields = ['id', 'customer', 'items', 'created_at', 'updated_at', 'total_price']

    def get_total_price(self, obj):
        return obj.total_price

class OrderItemSerializer(serializers.ModelSerializer):
    food_item = FoodItemSerializer(read_only=True)
    class Meta:
        model = OrderItem
        fields = ['id', 'food_item', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True, read_only=True)
    customer = serializers.PrimaryKeyRelatedField(read_only=True)  # ✅ Use ID only

    class Meta:
        model = Order
        fields = [
            'id', 'customer', 'order_items', 'total_price', 'status',
            'created_at', 'updated_at', 'delivery_address', 'phone', 'payment_method'
        ]
