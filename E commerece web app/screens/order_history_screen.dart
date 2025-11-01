
import 'package:flutter/material.dart';
import '../services/payment_service.dart';

class OrderHistoryScreen extends StatefulWidget {
  const OrderHistoryScreen({Key? key}) : super(key: key); 

  @override
  State<OrderHistoryScreen> createState() => _OrderHistoryScreenState();
}

class _OrderHistoryScreenState extends State<OrderHistoryScreen> {
  final PaymentService paymentService = PaymentService();
  List<Map<String, dynamic>> orders = [];
  bool isLoading = true;

  @override
  void initState() {
    super.initState();
    loadOrders();
  }

  Future<void> loadOrders() async {
    if (!mounted) return;
    setState(() => isLoading = true);

    try {
      final data = await paymentService.getOrderHistory();
      if (!mounted) return;
      setState(() {
        orders = List<Map<String, dynamic>>.from(data);
        isLoading = false;
      });
    } catch (e) {
      if (!mounted) return;
      setState(() {
        orders = [];
        isLoading = false;
      });
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text("Error loading orders: $e")),
          );
        }
      });
    }
  }

  String parseString(dynamic value) {
    if (value == null) return '';
    if (value is String) return value;
    return value.toString();
  }

  double parseDouble(dynamic value) {
    if (value == null) return 0.0;
    if (value is double) return value;
    if (value is int) return value.toDouble();
    if (value is String) return double.tryParse(value) ?? 0.0;
    if (value is Map) return parseDouble(value['amount'] ?? value['value']);
    return 0.0;
  }

  int parseOrderId(dynamic value) {
    if (value == null) return 0;
    if (value is int) return value;
    if (value is String) return int.tryParse(value) ?? 0;
    if (value is Map) return parseOrderId(value['id'] ?? value['value']);
    return 0;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("My Orders")),
      body: isLoading
          ? const Center(child: CircularProgressIndicator())
          : orders.isEmpty
              ? const Center(child: Text("No orders found"))
              : RefreshIndicator(
                  onRefresh: loadOrders,
                  child: ListView.builder(
                    itemCount: orders.length,
                    itemBuilder: (context, index) {
                      final order = orders[index];
                      final orderId = parseOrderId(order['id']);
                      final amount = parseDouble(order['total_price']).toStringAsFixed(2);
                      final status = parseString(order['status']);
                      final paymentMethod = parseString(order['payment_method']);
                      final createdAt = parseString(order['created_at']);

                      return Card(
                        margin: const EdgeInsets.all(10),
                        child: ListTile(
                          title: Text("Order #$orderId"),
                          subtitle: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const SizedBox(height: 4),
                              Text("Amount: \$$amount"),
                              Text("Payment: $paymentMethod"),
                              Text("Status: $status"),
                              Text("Date: $createdAt"),
                            ],
                          ),
                        ),
                      );
                    },
                  ),
                ),
    );
  }
}
