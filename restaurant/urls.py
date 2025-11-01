
# from django.urls import path
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
#     TokenVerifyView,
# )
# from . import views

# urlpatterns = [
#     # Categories
#     path('categories/', views.CategoryList.as_view(), name='category-list'),
#     path('categories/<int:pk>/', views.CategoryDetail.as_view(), name='category-detail'),

#     # Food items
#     path('food-items/', views.FoodItemList.as_view(), name='food-item-list'),
#     path('food-items/<int:pk>/', views.FoodItemDetail.as_view(), name='food-item-detail'),

#     # User auth
#     path('register/', views.RegisterView.as_view(), name='register'),
#     path('user/', views.get_current_user, name='current-user'),

#     # Cart
#     path('cart/', views.cart_view, name='cart'),
#     path('cart/items/<int:item_id>/', views.cart_item_view, name='cart-item'),

#     # Orders
#     path('orders/', views.order_view, name='order-list'),
#     path('orders/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),

#     # # Old session-based auth
#     # path('auth/login/', views.login_view, name='login'),
#     # path('auth/logout/', views.logout_view, name='logout'),

#     # JWT auth (recommended for React)
#     path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # Login → Access + Refresh token
#     path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # Refresh token
#     path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),    # Verify token
# ]


# from django.urls import path
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
#     TokenVerifyView,
# )
# from . import views

# urlpatterns = [
#     # Categories / Food
#     path('categories/', views.CategoryList.as_view(), name='category-list'),
#     path('categories/<int:pk>/', views.CategoryDetail.as_view(), name='category-detail'),
#     path('food-items/', views.FoodItemList.as_view(), name='food-item-list'),
#     path('food-items/<int:pk>/', views.FoodItemDetail.as_view(), name='food-item-detail'),

#     # Auth
#     path('register/', views.RegisterView.as_view(), name='register'),
#     path('user/', views.get_current_user, name='current-user'),

#     # Cart
#     path('cart/', views.cart_view, name='cart'),
#     path('cart/items/<int:item_id>/', views.cart_item_view, name='cart-item'),

#     # Orders / Payments
#     path('create-order/', views.create_order_payment, name='create-order'),
#     path('order-history/', views.order_history, name='order-history'),
#     path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel-order'),
#     path('orders/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),

#     # JWT
#     path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
#     path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
# ]


# from django.urls import path
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
#     TokenVerifyView,
# )
# from . import views

# urlpatterns = [
#     # Categories / Food
#     path('categories/', views.CategoryList.as_view(), name='category-list'),
#     path('categories/<int:pk>/', views.CategoryDetail.as_view(), name='category-detail'),
#     path('food-items/', views.FoodItemList.as_view(), name='food-item-list'),
#     path('food-items/<int:pk>/', views.FoodItemDetail.as_view(), name='food-item-detail'),

#     # Auth
#     path('register/', views.RegisterView.as_view(), name='register'),
#     path('user/', views.get_current_user, name='current-user'),

#     # Cart
#     path('cart/', views.cart_view, name='cart'),
#     path('cart/items/<int:item_id>/', views.cart_item_view, name='cart-item'),

#     # Orders / Payments
#     path('create-order/', views.create_order_payment, name='create-order'),
#     path('create-cod-order/', views.create_cod_order, name='create_cod_order'),  # <-- added
#     path('order-history/', views.order_history, name='order-history'),
#     path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel-order'),
#     path('orders/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),

#     # JWT
#     path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
#     path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
# ]




from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from . import views

urlpatterns = [
    # Categories / Food
    path('categories/', views.CategoryList.as_view(), name='category-list'),
    path('categories/<int:pk>/', views.CategoryDetail.as_view(), name='category-detail'),
    path('food-items/', views.FoodItemList.as_view(), name='food-item-list'),
    path('food-items/<int:pk>/', views.FoodItemDetail.as_view(), name='food-item-detail'),

    # Auth
    path('register/', views.RegisterView.as_view(), name='register'),
    path('user/', views.get_current_user, name='current-user'),

    # Cart
    path('cart/', views.cart_view, name='cart'),
    path('cart/items/<int:item_id>/', views.cart_item_view, name='cart-item'),

    # Orders / Payments
    path('create-order/', views.create_order_payment, name='create-order'),
    path('create-cod-order/', views.create_cod_order, name='create_cod_order'),  # ✅ Cash on Delivery order
    path('order-history/', views.order_history, name='order-history'),
    path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel-order'),
    path('orders/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),

    # JWT Authentication
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]
