
import 'package:flutter/foundation.dart'; 
import 'api_service.dart';

class PaymentService {
  final ApiService _api = ApiService();
  Future<List<Map<String, dynamic>>> getOrderHistory() async {
    final data = await _api.get('orders/');
    if (data is List) {
      return data.map<Map<String, dynamic>>((item) {
        if (item is Map) return Map<String, dynamic>.from(item);
        return {};
      }).toList();
    }
    return [];
  }
  Future<bool> cancelOrder(dynamic orderId) async {
    final id = parseInt(orderId);
    try {
      await _api.post('orders/$id/cancel/', {});
      return true;
    } catch (e, stack) {
      debugPrint('Cancel order error: $e'); 
      debugPrintStack(stackTrace: stack);  
      return false;
    }
  }

  Future<Map<String, dynamic>> createOrder(Map<String, dynamic> orderData) async {
    final data = await _api.post('create-order/', orderData);
    if (data is Map) return Map<String, dynamic>.from(data);
    return {};
  }

  int parseInt(dynamic value) {
    if (value == null) return 0;
    if (value is int) return value;
    if (value is String) return int.tryParse(value) ?? 0;
    if (value is Map && value['id'] != null) return parseInt(value['id']);
    return 0;
  }
}
