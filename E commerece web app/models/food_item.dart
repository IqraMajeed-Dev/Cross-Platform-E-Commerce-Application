
class FoodItem {
  final int id;
  final String name;
  final String? image;
  final double price;
  final String? categoryName; 
  final String? description;

  FoodItem({
    required this.id,
    required this.name,
    this.image,
    required this.price,
    this.categoryName,
    this.description,
  });

  factory FoodItem.fromJson(Map<String, dynamic> json) {
    return FoodItem(
      id: json['id'] is int
          ? json['id'] as int
          : int.tryParse(json['id'].toString()) ?? 0,
      name: json['name']?.toString() ?? 'Unknown',
      image: json['image']?.toString(), 
      price: json['price'] != null
          ? double.tryParse(json['price'].toString()) ?? 0.0
          : 0.0,
      categoryName: json['category'] != null
          ? (json['category'] is Map
              ? json['category']['name']?.toString() ?? 'Unknown'
              : json['category'].toString())
          : 'Unknown',
      description: json['description']?.toString() ?? '',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'image': image,
      'price': price,
      'category': categoryName,
      'description': description,
    };
  }
}
