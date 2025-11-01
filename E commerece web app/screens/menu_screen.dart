
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../models/category.dart';
import '../models/food_item.dart';
import '../services/api_service.dart';
import '../providers/cart_provider.dart';
import '../widgets/food_item_card.dart';

class MenuScreen extends StatefulWidget {
  const MenuScreen({Key? key}) : super(key: key); 

  @override
  State<MenuScreen> createState() => _MenuScreenState();
}

class _MenuScreenState extends State<MenuScreen> {
  final ApiService apiService = ApiService();
  List<Category> categories = [];
  List<FoodItem> foodItems = [];
  String selectedCategory = 'All';
  bool isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  Future<void> _loadData() async {
    try {
      final categoriesData = await apiService.get('categories/');
      final foodItemsData = await apiService.get('food-items/');

      if (!mounted) return;

      setState(() {
        categories = (categoriesData as List)
            .map((category) =>
                Category.fromJson(Map<String, dynamic>.from(category)))
            .toList();

        foodItems = (foodItemsData as List)
            .map((item) =>
                FoodItem.fromJson(Map<String, dynamic>.from(item)))
            .toList();

        isLoading = false;
      });
    } catch (e) {
      debugPrint('⚠️ Error loading data: $e'); 
      if (!mounted) return;
      setState(() {
        isLoading = false;
      });
    }
  }

  List<FoodItem> get filteredFoodItems {
    if (selectedCategory.toLowerCase() == 'all') return foodItems;
    return foodItems
        .where((item) =>
            (item.categoryName ?? '').toLowerCase() ==
            selectedCategory.toLowerCase())
        .toList();
  }

  @override
  Widget build(BuildContext context) {
    final cartProvider = Provider.of<CartProvider>(context);

    return Column(
      children: [
        SizedBox(
          height: 100,
          child: ListView.builder(
            scrollDirection: Axis.horizontal,
            itemCount: categories.length + 1,
            itemBuilder: (context, index) {
              if (index == 0) {
                return CategoryChip(
                  name: 'All',
                  isSelected: selectedCategory.toLowerCase() == 'all',
                  onTap: () {
                    if (!mounted) return;
                    setState(() => selectedCategory = 'All');
                  },
                );
              }
              final category = categories[index - 1];
              return CategoryChip(
                name: category.name,
                image: category.image,
                isSelected:
                    selectedCategory.toLowerCase() == category.name.toLowerCase(),
                onTap: () {
                  if (!mounted) return;
                  setState(() => selectedCategory = category.name);
                },
              );
            },
          ),
        ),

        Expanded(
          child: isLoading
              ? const Center(child: CircularProgressIndicator())
              : filteredFoodItems.isEmpty
                  ? const Center(child: Text('No items in this category'))
                  : GridView.builder(
                      padding: const EdgeInsets.all(8),
                      gridDelegate:
                          const SliverGridDelegateWithFixedCrossAxisCount(
                        crossAxisCount: 2,
                        crossAxisSpacing: 8,
                        mainAxisSpacing: 8,
                        childAspectRatio: 0.7,
                      ),
                      itemCount: filteredFoodItems.length,
                      itemBuilder: (context, index) {
                        final foodItem = filteredFoodItems[index];
                        return FoodItemCard(
                          foodItem: foodItem,
                          quantity: cartProvider.cartItems[foodItem.id] ?? 0,
                          onAdd: () =>
                              cartProvider.addToCart(foodItem.id),
                          onRemove: () =>
                              cartProvider.removeFromCart(foodItem.id),
                        );
                      },
                    ),
        ),
      ],
    );
  }
}

class CategoryChip extends StatelessWidget {
  final String name;
  final String? image;
  final bool isSelected;
  final VoidCallback onTap;

  const CategoryChip({
    Key? key,
    required this.name,
    this.image,
    required this.isSelected,
    required this.onTap,
  }) : super(key: key); 

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        margin: const EdgeInsets.all(8),
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        decoration: BoxDecoration(
          color: isSelected ? Colors.red : Colors.grey[200],
          borderRadius: BorderRadius.circular(20),
        ),
        child: Row(
          children: [
            if (image != null && image!.isNotEmpty)
              Container(
                width: 24,
                height: 24,
                margin: const EdgeInsets.only(right: 8),
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  image: DecorationImage(
                    image: NetworkImage(image!),
                    fit: BoxFit.cover,
                  ),
                ),
              ),
            Text(
              name,
              style: TextStyle(
                color: isSelected ? Colors.white : Colors.black,
                fontWeight: FontWeight.bold,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
