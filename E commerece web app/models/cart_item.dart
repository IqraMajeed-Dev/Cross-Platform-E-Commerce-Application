
import 'food_item.dart';

class CartItem {
  final int id;
  final FoodItem foodItem;
  int quantity;

  CartItem({
    required this.id,
    required this.foodItem,
    required this.quantity,
  });

  factory CartItem.fromJson(Map<String, dynamic> json) {
    return CartItem(
      id: json['id'],
      foodItem: FoodItem.fromJson(json['food_item']),
      quantity: json['quantity'],
    );
  }

  double get totalPrice => foodItem.price * quantity;
}
