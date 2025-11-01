
import 'package:flutter/foundation.dart';
import '../models/food_item.dart';
import '../services/api_service.dart';

class CartProvider with ChangeNotifier {
  final ApiService apiService = ApiService();
  Map<int, int> _cartItems = {};
  final Map<int, FoodItem> _foodItemsCache = {};
  Map<int, int> get cartItems => _cartItems;

  int get itemCount =>
      _cartItems.values.fold(0, (sum, quantity) => sum + quantity);

  double get totalPrice {
    double total = 0;
    _cartItems.forEach((itemId, quantity) {
      final foodItem = _foodItemsCache[itemId];
      if (foodItem != null) {
        total += foodItem.price * quantity;
      }
    });
    return total;
  }

  FoodItem? getFoodItem(int itemId) {
    return _foodItemsCache[itemId];
  }
  Future<void> loadCart() async {
    try {
      final response = await apiService.get('cart/');
      _cartItems = {};
      _foodItemsCache.clear();

      if (response != null && response is Map && response['items'] != null) {
        for (var item in response['items']) {
          final foodItem = FoodItem.fromJson(item['food_item']);
          _cartItems[foodItem.id] = item['quantity'] ?? 1;
          _foodItemsCache[foodItem.id] = foodItem;
        }
      }

      notifyListeners();
    } catch (_) {
    }
  }
  Future<void> addToCart(int itemId) async {
    try {
      await apiService.post('cart/', {
        'food_item_id': itemId,
        'quantity': 1,
      });

      _cartItems.update(itemId, (value) => value + 1, ifAbsent: () => 1);
      notifyListeners();
    } catch (_) {
    }
  }
  Future<void> removeFromCart(int itemId) async {
    try {
      if (_cartItems[itemId] == 1) {
        final cartResponse = await apiService.get('cart/');
        if (cartResponse != null && cartResponse['items'] != null) {
          for (var item in cartResponse['items']) {
            if (item['food_item']['id'] == itemId) {
              await apiService.delete('cart/items/${item['id']}/');
              break;
            }
          }
        }
        _cartItems.remove(itemId);
      } else {
        await apiService.post('cart/', {
          'food_item_id': itemId,
          'quantity': -1,
        });
        _cartItems.update(itemId, (value) => value - 1);
      }

      notifyListeners();
    } catch (_) {
    }
  }
  Future<void> clearCart() async {
    try {
      final cartResponse = await apiService.get('cart/');
      if (cartResponse != null && cartResponse['items'] != null) {
        for (var item in cartResponse['items']) {
          await apiService.delete('cart/items/${item['id']}/');
        }
      }

      _cartItems = {};
      _foodItemsCache.clear();
      notifyListeners();
    } catch (_) {
    }
  }
}
