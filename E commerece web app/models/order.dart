
import 'food_item.dart';

class Order {
  final int id;
  final double totalPrice;
  final String status;
  final DateTime createdAt;
  final String deliveryAddress;
  final String phone;
  final List<OrderItem> items;

  Order({
    required this.id,
    required this.totalPrice,
    required this.status,
    required this.createdAt,
    required this.deliveryAddress,
    required this.phone,
    required this.items,
  });

  factory Order.fromJson(Map<String, dynamic> json) {
    return Order(
      id: json['id'],
      totalPrice: double.parse(json['total_price'].toString()),
      status: json['status'],
      createdAt: DateTime.parse(json['created_at']),
      deliveryAddress: json['delivery_address'],
      phone: json['phone'],
      items: (json['order_items'] as List)
          .map((item) => OrderItem.fromJson(item))
          .toList(),
    );
  }
}

class OrderItem {
  final int id;
  final FoodItem foodItem;
  final int quantity;
  final double price;

  OrderItem({
    required this.id,
    required this.foodItem,
    required this.quantity,
    required this.price,
  });

  factory OrderItem.fromJson(Map<String, dynamic> json) {
    return OrderItem(
      id: json['id'],
      foodItem: FoodItem.fromJson(json['food_item']),
      quantity: json['quantity'],
      price: double.parse(json['price'].toString()),
    );
  }

  double get totalPrice => price * quantity;
}
