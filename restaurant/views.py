
# from rest_framework import generics, status, permissions
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404
# from django.contrib.auth import login, authenticate, logout
# from django.views.decorators.csrf import csrf_exempt
# from rest_framework.permissions import AllowAny
# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
# from .serializers import (
#     CategorySerializer, FoodItemSerializer, CustomerSerializer, 
#     CartSerializer, CartItemSerializer, OrderSerializer, 
#     RegisterSerializer, UserSerializer
# )

# @api_view(['GET'])
# @permission_classes([AllowAny])
# def home_view(request):
#     return Response({
#         'message': 'Welcome to Tomato Restaurant API',
#         'endpoints': {
#             'categories': '/api/categories/',
#             'food_items': '/api/food-items/',
#             'register': '/api/register/',
#             'login': '/api/login/',
#             'cart': '/api/cart/',
#             'orders': '/api/orders/'
#         }
#     })

# # Category Views
# class CategoryList(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryDetail(generics.RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# # FoodItem Views
# class FoodItemList(generics.ListAPIView):
#     serializer_class = FoodItemSerializer
    
#     def get_queryset(self):
#         queryset = FoodItem.objects.all()
#         category = self.request.query_params.get('category', None)
#         if category and category != 'All':
#             queryset = queryset.filter(category__name=category)
#         return queryset

# class FoodItemDetail(generics.RetrieveAPIView):
#     queryset = FoodItem.objects.all()
#     serializer_class = FoodItemSerializer

# # Authentication Views
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     permission_classes = [permissions.AllowAny]
#     serializer_class = RegisterSerializer

# @api_view(['POST'])
# @permission_classes([AllowAny])
# @csrf_exempt
# def login_view(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
    
#     user = authenticate(request, username=username, password=password)
#     if user is not None:
#         login(request, user)
#         return Response({'message': 'Login successful'})
#     else:
#         return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

# @api_view(['POST'])
# def logout_view(request):
#     logout(request)
#     return Response({'message': 'Logout successful'})

# @api_view(['GET'])
# def get_current_user(request):
#     if request.user.is_authenticated:
#         customer, created = Customer.objects.get_or_create(user=request.user)
#         serializer = CustomerSerializer(customer)
#         return Response(serializer.data)
#     return Response({'error': 'Not authenticated'}, status=status.HTTP_401_UNAUTHORIZED)

# # Cart Views
# @api_view(['GET', 'POST'])
# def cart_view(request):
#     if not request.user.is_authenticated:
#         return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
#     customer, created = Customer.objects.get_or_create(user=request.user)
#     cart, created = Cart.objects.get_or_create(customer=customer)
    
#     if request.method == 'GET':
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
    
#     elif request.method == 'POST':
#         food_item_id = request.data.get('food_item_id')
#         quantity = request.data.get('quantity', 1)
        
#         if not food_item_id:
#             return Response({'error': 'food_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        
#         food_item = get_object_or_404(FoodItem, id=food_item_id)
        
#         cart_item, created = CartItem.objects.get_or_create(
#             cart=cart, 
#             food_item=food_item,
#             defaults={'quantity': quantity}
#         )
        
#         if not created:
#             cart_item.quantity += int(quantity)
#             cart_item.save()
        
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)

# @api_view(['PUT', 'DELETE'])
# def cart_item_view(request, item_id):
#     if not request.user.is_authenticated:
#         return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    
#     if request.method == 'PUT':
#         quantity = request.data.get('quantity')
#         if quantity is not None:
#             cart_item.quantity = quantity
#             cart_item.save()
        
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
    
#     elif request.method == 'DELETE':
#         cart_item.delete()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)

# # Order Views
# @api_view(['GET', 'POST'])
# def order_view(request):
#     if not request.user.is_authenticated:
#         return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
#     customer = get_object_or_404(Customer, user=request.user)
    
#     if request.method == 'GET':
#         orders = Order.objects.filter(customer=customer).order_by('-created_at')
#         serializer = OrderSerializer(orders, many=True)
#         return Response(serializer.data)
    
#     elif request.method == 'POST':
#         # Get cart items
#         cart = get_object_or_404(Cart, customer=customer)
#         cart_items = cart.items.all()
        
#         if not cart_items:
#             return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        
#         # Calculate total price
#         total_price = sum(item.total_price for item in cart_items)
        
#         # Create order
#         order = Order.objects.create(
#             customer=customer,
#             total_price=total_price,
#             delivery_address=request.data.get('delivery_address', ''),
#             phone=request.data.get('phone', '')
#         )
        
#         # Create order items
#         for cart_item in cart_items:
#             OrderItem.objects.create(
#                 order=order,
#                 food_item=cart_item.food_item,
#                 quantity=cart_item.quantity,
#                 price=cart_item.food_item.price
#             )
        
#         # Clear cart
#         cart.items.all().delete()
        
#         serializer = OrderSerializer(order)
#         return Response(serializer.data, status=status.HTTP_201_CREATED)

# class OrderDetail(generics.RetrieveAPIView):
#     serializer_class = OrderSerializer
#     permission_classes = [permissions.IsAuthenticated]
    
#     def get_queryset(self):
#         customer = get_object_or_404(Customer, user=self.request.user)
#         return Order.objects.filter(customer=customer)


# from rest_framework import generics, status, permissions
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404
# from django.contrib.auth import authenticate, login, logout
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
# from .serializers import (
#     CategorySerializer, FoodItemSerializer, CustomerSerializer,
#     CartSerializer, CartItemSerializer, OrderSerializer, RegisterSerializer, UserSerializer
# )

# # Home
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def home_view(request):
#     return Response({
#         'message': 'Welcome to Tomato Restaurant API',
#         'endpoints': {
#             'categories': '/api/categories/',
#             'food_items': '/api/food-items/',
#             'register': '/api/register/',
#             'login': '/api/auth/token/',
#             'cart': '/api/cart/',
#             'orders': '/api/orders/'
#         }
#     })

# # Category Views
# class CategoryList(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# class CategoryDetail(generics.RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer

# # FoodItem Views
# class FoodItemList(generics.ListAPIView):
#     serializer_class = FoodItemSerializer
#     def get_queryset(self):
#         queryset = FoodItem.objects.all()
#         category = self.request.query_params.get('category', None)
#         if category and category != 'All':
#             queryset = queryset.filter(category__name=category)
#         return queryset

# class FoodItemDetail(generics.RetrieveAPIView):
#     queryset = FoodItem.objects.all()
#     serializer_class = FoodItemSerializer

# # Authentication Views
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     permission_classes = [AllowAny]
#     serializer_class = RegisterSerializer

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def get_current_user(request):
#     customer, created = Customer.objects.get_or_create(user=request.user)
#     serializer = CustomerSerializer(customer)
#     return Response(serializer.data)

# # Cart Views
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def cart_view(request):
#     customer, _ = Customer.objects.get_or_create(user=request.user)
#     cart, _ = Cart.objects.get_or_create(customer=customer)
#     if request.method == 'GET':
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
#     # POST: add item
#     food_item_id = request.data.get('food_item_id')
#     quantity = int(request.data.get('quantity', 1))
#     if not food_item_id:
#         return Response({'error': 'food_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)
#     food_item = get_object_or_404(FoodItem, id=food_item_id)
#     cart_item, created = CartItem.objects.get_or_create(cart=cart, food_item=food_item, defaults={'quantity': quantity})
#     if not created:
#         cart_item.quantity += quantity
#         cart_item.save()
#     serializer = CartSerializer(cart)
#     return Response(serializer.data)

# @api_view(['PUT', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def cart_item_view(request, item_id):
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
#     if request.method == 'PUT':
#         quantity = request.data.get('quantity')
#         if quantity is not None:
#             cart_item.quantity = int(quantity)
#             cart_item.save()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
#     else:
#         cart_item.delete()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)

# # Create order endpoint (payment-aware)
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def create_order_payment(request):
#     """
#     Expects optional: payment_method (default 'COD'), delivery_address, phone
#     If payment_method == 'COD' -> create order, return details.
#     If payment_method == 'Wallet' -> placeholder logic (must implement wallet model).
#     """
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_items = cart.items.all()
#     if not cart_items:
#         return Response({'success': False, 'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

#     payment_method = request.data.get('payment_method', 'COD')
#     delivery_address = request.data.get('delivery_address', customer.address or '')
#     phone = request.data.get('phone', customer.phone or '')
#     # Calculate total
#     total_price = sum(item.total_price for item in cart_items)

#     # Simple Wallet placeholder (not implemented): if Wallet chosen, return not implemented
#     if payment_method == 'Wallet':
#         # Implement your wallet check here. For now return error.
#         return Response({'success': False, 'error': 'Wallet payment not implemented'}, status=status.HTTP_400_BAD_REQUEST)

#     # Create Order
#     order = Order.objects.create(
#         customer=customer,
#         total_price=total_price,
#         delivery_address=delivery_address,
#         phone=phone,
#         payment_method=payment_method,
#         status='pending'
#     )

#     # Create OrderItems
#     for ci in cart_items:
#         OrderItem.objects.create(
#             order=order,
#             food_item=ci.food_item,
#             quantity=ci.quantity,
#             price=ci.food_item.price
#         )

#     # Clear cart
#     cart.items.all().delete()

#     serializer = OrderSerializer(order)
#     # Return success + order details
#     return Response({'success': True, 'order': serializer.data})

# # Order list (history)
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def order_history(request):
#     customer = get_object_or_404(Customer, user=request.user)
#     orders = Order.objects.filter(customer=customer).order_by('-created_at')
#     serializer = OrderSerializer(orders, many=True)
#     return Response({'orders': serializer.data})

# # Cancel order
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def cancel_order(request, order_id):
#     try:
#         order = Order.objects.get(id=order_id, customer__user=request.user)
#     except Order.DoesNotExist:
#         return Response({'success': False, 'message': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

#     if order.status in ['cancelled', 'delivered']:
#         return Response({'success': False, 'message': f'Cannot cancel order with status {order.status}'}, status=status.HTTP_400_BAD_REQUEST)

#     order.status = 'cancelled'
#     order.save()
#     serializer = OrderSerializer(order)
#     return Response({'success': True, 'order': serializer.data, 'message': 'Order cancelled'})

# # Order detail view
# class OrderDetail(generics.RetrieveAPIView):
#     serializer_class = OrderSerializer
#     permission_classes = [IsAuthenticated]
#     def get_queryset(self):
#         customer = get_object_or_404(Customer, user=self.request.user)
#         return Order.objects.filter(customer=customer)





# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json

# from rest_framework import generics, status, permissions
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404
# from django.contrib.auth import authenticate, login, logout
# from rest_framework.permissions import AllowAny, IsAuthenticated

# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
# from .serializers import (
#     CategorySerializer, FoodItemSerializer, CustomerSerializer,
#     CartSerializer, CartItemSerializer, OrderSerializer, RegisterSerializer, UserSerializer
# )

# # =====================
# # Home
# # =====================
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def home_view(request):
#     return Response({
#         'message': 'Welcome to Tomato Restaurant API',
#         'endpoints': {
#             'categories': '/api/categories/',
#             'food_items': '/api/food-items/',
#             'register': '/api/register/',
#             'login': '/api/auth/token/',
#             'cart': '/api/cart/',
#             'orders': '/api/orders/'
#         }
#     })


# # =====================
# # Category Views
# # =====================
# class CategoryList(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer


# class CategoryDetail(generics.RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer


# # =====================
# # FoodItem Views
# # =====================
# class FoodItemList(generics.ListAPIView):
#     serializer_class = FoodItemSerializer

#     def get_queryset(self):
#         queryset = FoodItem.objects.all()
#         category = self.request.query_params.get('category', None)
#         if category and category != 'All':
#             queryset = queryset.filter(category__name=category)
#         return queryset


# class FoodItemDetail(generics.RetrieveAPIView):
#     queryset = FoodItem.objects.all()
#     serializer_class = FoodItemSerializer


# # =====================
# # Authentication Views
# # =====================
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     permission_classes = [AllowAny]
#     serializer_class = RegisterSerializer


# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def get_current_user(request):
#     customer, created = Customer.objects.get_or_create(user=request.user)
#     serializer = CustomerSerializer(customer)
#     return Response(serializer.data)


# # =====================
# # Cart Views
# # =====================
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def cart_view(request):
#     customer, _ = Customer.objects.get_or_create(user=request.user)
#     cart, _ = Cart.objects.get_or_create(customer=customer)

#     if request.method == 'GET':
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)

#     # POST: add item
#     food_item_id = request.data.get('food_item_id')
#     quantity = int(request.data.get('quantity', 1))

#     if not food_item_id:
#         return Response({'error': 'food_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)

#     food_item = get_object_or_404(FoodItem, id=food_item_id)
#     cart_item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         food_item=food_item,
#         defaults={'quantity': quantity}
#     )

#     if not created:
#         cart_item.quantity += quantity
#         cart_item.save()

#     serializer = CartSerializer(cart)
#     return Response(serializer.data)


# @api_view(['PUT', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def cart_item_view(request, item_id):
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

#     if request.method == 'PUT':
#         quantity = request.data.get('quantity')
#         if quantity is not None:
#             cart_item.quantity = int(quantity)
#             cart_item.save()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
#     else:
#         cart_item.delete()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)


# # =====================
# # Order Creation
# # =====================

# # Raw JSON-based COD order (your original version)
# @csrf_exempt
# def create_cod_order(request):
#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body)

#             customer = Customer.objects.get(user=request.user)

#             # Create order
#             order = Order.objects.create(
#                 customer=customer,
#                 total_price=data['total_amount'],
#                 payment_method='COD',
#                 delivery_address=data['shipping_address'],
#                 phone=data['contact_number']
#             )

#             # Add order items
#             for item in data['items']:
#                 food_item = FoodItem.objects.get(id=item['product_id'])
#                 OrderItem.objects.create(
#                     order=order,
#                     food_item=food_item,
#                     quantity=item['quantity'],
#                     price=food_item.price
#                 )

#             return JsonResponse({
#                 'success': True,
#                 'order_id': order.id,
#                 'message': 'Order placed successfully. You will pay when your order is delivered.'
#             })

#         except Exception as e:
#             return JsonResponse({
#                 'success': False,
#                 'error': str(e)
#             })

#     return JsonResponse({'error': 'Invalid request method'})


# # DRF-based order creation (supports COD, Wallet placeholder)
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def create_order_payment(request):
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_items = cart.items.all()

#     if not cart_items:
#         return Response({'success': False, 'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

#     payment_method = request.data.get('payment_method', 'COD')
#     delivery_address = request.data.get('delivery_address', customer.address or '')
#     phone = request.data.get('phone', customer.phone or '')

#     # Calculate total
#     total_price = sum(item.total_price for item in cart_items)

#     if payment_method == 'Wallet':
#         return Response({'success': False, 'error': 'Wallet payment not implemented'}, status=status.HTTP_400_BAD_REQUEST)

#     # Create Order
#     order = Order.objects.create(
#         customer=customer,
#         total_price=total_price,
#         delivery_address=delivery_address,
#         phone=phone,
#         payment_method=payment_method,
#         status='pending'
#     )

#     # Create OrderItems
#     for ci in cart_items:
#         OrderItem.objects.create(
#             order=order,
#             food_item=ci.food_item,
#             quantity=ci.quantity,
#             price=ci.food_item.price
#         )

#     # Clear cart
#     cart.items.all().delete()

#     serializer = OrderSerializer(order)
#     return Response({'success': True, 'order': serializer.data})


# # =====================
# # Order Management
# # =====================
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def order_history(request):
#     customer = get_object_or_404(Customer, user=request.user)
#     orders = Order.objects.filter(customer=customer).order_by('-created_at')
#     serializer = OrderSerializer(orders, many=True)
#     return Response({'orders': serializer.data})


# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def cancel_order(request, order_id):
#     try:
#         order = Order.objects.get(id=order_id, customer__user=request.user)
#     except Order.DoesNotExist:
#         return Response({'success': False, 'message': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

#     if order.status in ['cancelled', 'delivered']:
#         return Response({'success': False, 'message': f'Cannot cancel order with status {order.status}'}, status=status.HTTP_400_BAD_REQUEST)

#     order.status = 'cancelled'
#     order.save()
#     serializer = OrderSerializer(order)
#     return Response({'success': True, 'order': serializer.data, 'message': 'Order cancelled'})


# class OrderDetail(generics.RetrieveAPIView):
#     serializer_class = OrderSerializer
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         customer = get_object_or_404(Customer, user=self.request.user)
#         return Order.objects.filter(customer=customer)


# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json

# from rest_framework import generics, status
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404
# from rest_framework.permissions import AllowAny, IsAuthenticated

# from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
# from .serializers import (
#     CategorySerializer, FoodItemSerializer, CustomerSerializer,
#     CartSerializer, OrderSerializer, RegisterSerializer
# )

# # =====================
# # Home
# # =====================
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def home_view(request):
#     return Response({
#         'message': 'Welcome to Tomato Restaurant API',
#         'endpoints': {
#             'categories': '/api/categories/',
#             'food_items': '/api/food-items/',
#             'register': '/api/register/',
#             'login': '/api/auth/token/',
#             'cart': '/api/cart/',
#             'orders': '/api/orders/'
#         }
#     })


# # =====================
# # Category Views
# # =====================
# class CategoryList(generics.ListAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer


# class CategoryDetail(generics.RetrieveAPIView):
#     queryset = Category.objects.all()
#     serializer_class = CategorySerializer


# # =====================
# # FoodItem Views
# # =====================
# class FoodItemList(generics.ListAPIView):
#     serializer_class = FoodItemSerializer

#     def get_queryset(self):
#         queryset = FoodItem.objects.all()
#         category = self.request.query_params.get('category', None)
#         if category and category != 'All':
#             queryset = queryset.filter(category__name=category)
#         return queryset


# class FoodItemDetail(generics.RetrieveAPIView):
#     queryset = FoodItem.objects.all()
#     serializer_class = FoodItemSerializer


# # =====================
# # Authentication Views
# # =====================
# class RegisterView(generics.CreateAPIView):
#     queryset = User.objects.all()
#     permission_classes = [AllowAny]
#     serializer_class = RegisterSerializer


# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def get_current_user(request):
#     customer, created = Customer.objects.get_or_create(user=request.user)
#     serializer = CustomerSerializer(customer)
#     return Response(serializer.data)


# # =====================
# # Cart Views
# # =====================
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def cart_view(request):
#     customer, _ = Customer.objects.get_or_create(user=request.user)
#     cart, _ = Cart.objects.get_or_create(customer=customer)

#     if request.method == 'GET':
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)

#     # POST: Add item
#     food_item_id = request.data.get('food_item_id')
#     quantity = int(request.data.get('quantity', 1))

#     if not food_item_id:
#         return Response({'success': False, 'error': 'food_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)

#     food_item = get_object_or_404(FoodItem, id=food_item_id)
#     cart_item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         food_item=food_item,
#         defaults={'quantity': quantity}
#     )

#     if not created:
#         cart_item.quantity += quantity
#         cart_item.save()

#     serializer = CartSerializer(cart)
#     return Response(serializer.data)


# @api_view(['PUT', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def cart_item_view(request, item_id):
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

#     if request.method == 'PUT':
#         quantity = request.data.get('quantity')
#         if quantity is not None:
#             cart_item.quantity = int(quantity)
#             cart_item.save()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)
#     else:
#         cart_item.delete()
#         serializer = CartSerializer(cart)
#         return Response(serializer.data)


# # =====================
# # Order Creation
# # =====================

# # JSON-based COD order (raw request body)
# @csrf_exempt
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def create_cod_order(request):
#     try:
#         data = request.data  # DRF handles JSON automatically
#         customer = Customer.objects.get(user=request.user)

#         if not data.get('items'):
#             return Response({'success': False, 'error': 'No items provided'}, status=status.HTTP_400_BAD_REQUEST)

#         # Create order
#         order = Order.objects.create(
#             customer=customer,
#             total_price=data['total_amount'],
#             payment_method='COD',
#             delivery_address=data['shipping_address'],
#             phone=data['contact_number'],
#             status='pending'
#         )

#         # Add order items
#         for item in data['items']:
#             food_item = FoodItem.objects.get(id=item['product_id'])
#             OrderItem.objects.create(
#                 order=order,
#                 food_item=food_item,
#                 quantity=item['quantity'],
#                 price=food_item.price
#             )

#         return Response({
#             'success': True,
#             'order_id': order.id,
#             'message': 'Order placed successfully (Cash on Delivery).'
#         })

#     except Exception as e:
#         return Response({'success': False, 'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


# # DRF-based order creation (supports COD, Wallet placeholder)
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def create_order_payment(request):
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = get_object_or_404(Cart, customer=customer)
#     cart_items = cart.items.all()

#     if not cart_items:
#         return Response({'success': False, 'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

#     payment_method = request.data.get('payment_method', 'COD')
#     delivery_address = request.data.get('delivery_address', customer.address or '')
#     phone = request.data.get('phone', customer.phone or '')

#     # Calculate total
#     total_price = sum(item.total_price for item in cart_items)

#     if payment_method == 'Wallet':
#         return Response({'success': False, 'error': 'Wallet payment not implemented'}, status=status.HTTP_400_BAD_REQUEST)

#     # Create Order
#     order = Order.objects.create(
#         customer=customer,
#         total_price=total_price,
#         delivery_address=delivery_address,
#         phone=phone,
#         payment_method=payment_method,
#         status='pending'
#     )

#     # Create OrderItems
#     for ci in cart_items:
#         OrderItem.objects.create(
#             order=order,
#             food_item=ci.food_item,
#             quantity=ci.quantity,
#             price=ci.food_item.price
#         )

#     # Clear cart
#     cart.items.all().delete()

#     serializer = OrderSerializer(order)
#     return Response({'success': True, 'order': serializer.data})


# # =====================
# # Order Management
# # =====================
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def order_history(request):
#     customer = get_object_or_404(Customer, user=request.user)
#     orders = Order.objects.filter(customer=customer).order_by('-created_at')
#     serializer = OrderSerializer(orders, many=True)
#     return Response({'orders': serializer.data})


# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def cancel_order(request, order_id):
#     try:
#         order = Order.objects.get(id=order_id, customer__user=request.user)
#     except Order.DoesNotExist:
#         return Response({'success': False, 'message': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

#     if order.status in ['cancelled', 'delivered']:
#         return Response({'success': False, 'message': f'Cannot cancel order with status {order.status}'}, status=status.HTTP_400_BAD_REQUEST)

#     order.status = 'cancelled'
#     order.save()
#     serializer = OrderSerializer(order)
#     return Response({'success': True, 'order': serializer.data, 'message': 'Order cancelled'})


# class OrderDetail(generics.RetrieveAPIView):
#     serializer_class = OrderSerializer
#     permission_classes = [IsAuthenticated]

#     def get_queryset(self):
#         customer = get_object_or_404(Customer, user=self.request.user)
#         return Order.objects.filter(customer=customer)




from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Category, FoodItem, Customer, Cart, CartItem, Order, OrderItem
from .serializers import (
    CategorySerializer, FoodItemSerializer, CustomerSerializer,
    CartSerializer, OrderSerializer, RegisterSerializer
)

# =====================
# Home (fixes your ImportError)
# =====================
@api_view(['GET'])
@permission_classes([AllowAny])
def home_view(request):
    return Response({
        'message': 'Welcome to Tomato Restaurant API',
        'endpoints': {
            'categories': '/api/categories/',
            'food_items': '/api/food-items/',
            'register': '/api/register/',
            'login': '/api/auth/token/',
            'cart': '/api/cart/',
            'orders': '/api/orders/'
        }
    })


# =====================
# Category Views
# =====================
class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryDetail(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# =====================
# FoodItem Views
# =====================
class FoodItemList(generics.ListAPIView):
    serializer_class = FoodItemSerializer

    def get_queryset(self):
        queryset = FoodItem.objects.all()
        category = self.request.query_params.get('category', None)
        if category and category != 'All':
            queryset = queryset.filter(category__name=category)
        return queryset


class FoodItemDetail(generics.RetrieveAPIView):
    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer


# =====================
# Authentication Views
# =====================
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    customer, created = Customer.objects.get_or_create(user=request.user)
    serializer = CustomerSerializer(customer)
    return Response(serializer.data)


# =====================
# Cart Views
# =====================
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def cart_view(request):
    customer, _ = Customer.objects.get_or_create(user=request.user)
    cart, _ = Cart.objects.get_or_create(customer=customer)

    if request.method == 'GET':
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    food_item_id = request.data.get('food_item_id')
    quantity = int(request.data.get('quantity', 1))

    if not food_item_id:
        return Response({'success': False, 'error': 'food_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)

    food_item = get_object_or_404(FoodItem, id=food_item_id)
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        food_item=food_item,
        defaults={'quantity': quantity}
    )

    if not created:
        cart_item.quantity += quantity
        cart_item.save()

    serializer = CartSerializer(cart)
    return Response(serializer.data)


@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def cart_item_view(request, item_id):
    customer = get_object_or_404(Customer, user=request.user)
    cart = get_object_or_404(Cart, customer=customer)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)

    if request.method == 'PUT':
        quantity = request.data.get('quantity')
        if quantity is not None:
            cart_item.quantity = int(quantity)
            cart_item.save()
        serializer = CartSerializer(cart)
        return Response(serializer.data)
    else:
        cart_item.delete()
        serializer = CartSerializer(cart)
        return Response(serializer.data)


# =====================
# Order Creation
# =====================
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_cod_order(request):
    """Create Cash on Delivery order using items from the user's cart."""
    try:
        customer = get_object_or_404(Customer, user=request.user)
        cart = get_object_or_404(Cart, customer=customer)
        cart_items = cart.items.all()

        if not cart_items:
            return Response({'success': False, 'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

        delivery_address = request.data.get('delivery_address')
        phone = request.data.get('phone')
        payment_method = request.data.get('payment_method', 'COD')

        if not delivery_address or not phone:
            return Response({'success': False, 'error': 'delivery_address and phone are required'}, status=status.HTTP_400_BAD_REQUEST)

        total_price = sum(item.total_price for item in cart_items)

        order = Order.objects.create(
            customer=customer,
            total_price=total_price,
            delivery_address=delivery_address,
            phone=phone,
            payment_method=payment_method,
            status='pending'
        )

        for ci in cart_items:
            OrderItem.objects.create(
                order=order,
                food_item=ci.food_item,
                quantity=ci.quantity,
                price=ci.food_item.price
            )

        cart.items.all().delete()

        serializer = OrderSerializer(order)
        return Response({'success': True, 'order': serializer.data, 'message': 'Order placed successfully (COD).'})
    except Exception as e:
        return Response({'success': False, 'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order_payment(request):
    customer = get_object_or_404(Customer, user=request.user)
    cart = get_object_or_404(Cart, customer=customer)
    cart_items = cart.items.all()

    if not cart_items:
        return Response({'success': False, 'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

    payment_method = request.data.get('payment_method', 'COD')
    delivery_address = request.data.get('delivery_address', customer.address or '')
    phone = request.data.get('phone', customer.phone or '')

    total_price = sum(item.total_price for item in cart_items)

    order = Order.objects.create(
        customer=customer,
        total_price=total_price,
        delivery_address=delivery_address,
        phone=phone,
        payment_method=payment_method,
        status='pending'
    )

    for ci in cart_items:
        OrderItem.objects.create(
            order=order,
            food_item=ci.food_item,
            quantity=ci.quantity,
            price=ci.food_item.price
        )

    cart.items.all().delete()

    serializer = OrderSerializer(order)
    return Response({'success': True, 'order': serializer.data})


# =====================
# Order Management
# =====================
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_history(request):
    customer = get_object_or_404(Customer, user=request.user)
    orders = Order.objects.filter(customer=customer).order_by('-created_at')
    serializer = OrderSerializer(orders, many=True)
    return Response({'orders': serializer.data})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_order(request, order_id):
    try:
        order = Order.objects.get(id=order_id, customer__user=request.user)
    except Order.DoesNotExist:
        return Response({'success': False, 'message': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

    if order.status in ['cancelled', 'delivered']:
        return Response({'success': False, 'message': f'Cannot cancel order with status {order.status}'}, status=status.HTTP_400_BAD_REQUEST)

    order.status = 'cancelled'
    order.save()
    serializer = OrderSerializer(order)
    return Response({'success': True, 'order': serializer.data, 'message': 'Order cancelled'})


class OrderDetail(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        customer = get_object_or_404(Customer, user=self.request.user)
        return Order.objects.filter(customer=customer)
