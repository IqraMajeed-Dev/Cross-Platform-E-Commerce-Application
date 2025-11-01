
# from django.db import models
# from django.contrib.auth.models import User
# from django.core.validators import MinValueValidator
# # Create your models here.

# class Category(models.Model):
#     name = models.CharField(max_length=100)
#     image = models.ImageField(upload_to='category_images/')
    
#     def __str__(self):
#         return self.name

# class FoodItem(models.Model):
#     name = models.CharField(max_length=200)
#     price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
#     description = models.TextField()
#     image = models.ImageField(upload_to='food_images/')
#     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='food_items')
    
#     def __str__(self):
#         return self.name

# class Customer(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     phone = models.CharField(max_length=15, blank=True)
#     address = models.TextField(blank=True)
    
#     def __str__(self):
#         return self.user.username

# class Cart(models.Model):
#     customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='cart')
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
    
#     def __str__(self):
#         return f"Cart of {self.customer.user.username}"
    
#     @property
#     def total_price(self):
#         return sum(item.total_price for item in self.items.all())

# class CartItem(models.Model):
#     cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
#     food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    
#     def __str__(self):
#         return f"{self.quantity} x {self.food_item.name}"
    
#     @property
#     def total_price(self):
#         return self.food_item.price * self.quantity

# class Order(models.Model):
#     STATUS_CHOICES = [
#         ('pending', 'Pending'),
#         ('confirmed', 'Confirmed'),
#         ('preparing', 'Preparing'),
#         ('out_for_delivery', 'Out for Delivery'),
#         ('delivered', 'Delivered'),
#         ('cancelled', 'Cancelled'),
#     ]
    
#     customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
#     items = models.ManyToManyField(FoodItem, through='OrderItem')
#     total_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     delivery_address = models.TextField()
#     phone = models.CharField(max_length=15)
    
#     def __str__(self):
#         return f"Order #{self.id} by {self.customer.user.username}"

# class OrderItem(models.Model):
#     order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
#     food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
#     price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    
#     def __str__(self):
#         return f"{self.quantity} x {self.food_item.name} in Order #{self.order.id}"



from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# =====================
# Category & Food Items
# =====================

class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='category_images/')
    
    def __str__(self):
        return self.name


class FoodItem(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    description = models.TextField()
    image = models.ImageField(upload_to='food_images/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='food_items')
    
    def __str__(self):
        return self.name


# ============
# Customer Info
# ============

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    
    def __str__(self):
        return self.user.username


# ==========
# Cart System
# ==========

class Cart(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Cart of {self.customer.user.username}"
    
    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    
    def __str__(self):
        return f"{self.quantity} x {self.food_item.name}"
    
    @property
    def total_price(self):
        return self.food_item.price * self.quantity


# ==========
# Order System
# ==========

class Order(models.Model):
    PAYMENT_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('ONLINE', 'Online Payment'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    items = models.ManyToManyField(FoodItem, through='OrderItem')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='COD')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delivery_address = models.TextField()
    phone = models.CharField(max_length=15)
    
    def __str__(self):
        return f"Order #{self.id} by {self.customer.user.username}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    
    def __str__(self):
        return f"{self.quantity} x {self.food_item.name} in Order #{self.order.id}"
