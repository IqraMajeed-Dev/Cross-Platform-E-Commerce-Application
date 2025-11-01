
import 'package:shared_preferences/shared_preferences.dart';
import 'api_service.dart';

class AuthService {
  final ApiService apiService = ApiService();
  Future<bool> login(String username, String password) async {
    try {
      final response = await apiService.post('auth/token', {
        'username': username,
        'password': password,
      });

      final prefs = await SharedPreferences.getInstance();
      if (response is Map && response.containsKey('access')) {
        await prefs.setString('accessToken', response['access'] ?? '');
        await prefs.setString('refreshToken', response['refresh'] ?? '');
        return true;
      }
      return false;
    } catch (_) {
      return false;
    }
  }
  Future<bool> register(
    String username,
    String email,
    String password,
    String firstName,
    String lastName,
  ) async {
    try {
      await apiService.post('register', {
        'username': username,
        'email': email,
        'password': password,
        'first_name': firstName,
        'last_name': lastName,
      });
      return await login(username, password);
    } catch (_) {
      return false;
    }
  }
  Future<bool> isLoggedIn() async {
    final prefs = await SharedPreferences.getInstance();
    final token = prefs.getString('accessToken');
    return token != null && token.isNotEmpty;
  }
  Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('accessToken');
    await prefs.remove('refreshToken');
  }
  Future<String?> getToken() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString('accessToken');
  }
}
