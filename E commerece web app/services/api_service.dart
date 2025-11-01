
import 'dart:convert';
import 'package:flutter/foundation.dart'; 
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class ApiService {
 
  static const String baseUrl = 'http://localhost:8000/api/';
  String _fixEndpoint(String endpoint) {
    if (!endpoint.endsWith('/')) {
      return '$endpoint/';
    }
    return endpoint;
  }
  Future<Map<String, String>> _getHeaders() async {
    final prefs = await SharedPreferences.getInstance();
    final token = prefs.getString('accessToken');
    return {
      'Content-Type': 'application/json',
      if (token != null && token.isNotEmpty) 'Authorization': 'Bearer $token',
    };
  }

  dynamic safeDecode(String body) {
    try {
      return json.decode(body);
    } catch (e) {
      debugPrint('❌ JSON decode error: $e');
      return null;
    }
  }
  dynamic _handleResponse(http.Response response) {
    final decodedBody = safeDecode(response.body);

    if (response.statusCode >= 200 && response.statusCode < 300) {
      return decodedBody;
    } else if (response.statusCode == 401) {
      throw Exception('Authentication failed: ${response.statusCode}');
    } else {
      String errorMessage = 'Request failed: ${response.statusCode}';
      if (decodedBody != null) {
        if (decodedBody is Map<String, dynamic>) {
          if (decodedBody.containsKey('detail')) {
            errorMessage = decodedBody['detail'];
          } else if (decodedBody.containsKey('message')) {
            errorMessage = decodedBody['message'];
          } else if (decodedBody.containsKey('error')) {
            errorMessage = decodedBody['error'];
          } else if (decodedBody.containsKey('non_field_errors')) {
            errorMessage = decodedBody['non_field_errors'][0];
          }
        }
      }
      throw Exception(errorMessage);
    }
  }
  Future<dynamic> get(String endpoint) async {
    try {
      endpoint = _fixEndpoint(endpoint);
      final url = Uri.parse('$baseUrl$endpoint');
      final headers = await _getHeaders();

      final response = await http.get(url, headers: headers);
      return _handleResponse(response);
    } catch (e) {
      debugPrint('❌ GET request error: $e');
      rethrow;
    }
  }
  Future<dynamic> post(String endpoint, dynamic data) async {
    try {
      endpoint = _fixEndpoint(endpoint);
      final url = Uri.parse('$baseUrl$endpoint');
      final headers = await _getHeaders();

      final response = await http.post(
        url,
        headers: headers,
        body: json.encode(data),
      );
      return _handleResponse(response);
    } catch (e) {
      debugPrint('❌ POST request error: $e');
      rethrow;
    }
  }
  Future<dynamic> put(String endpoint, dynamic data) async {
    try {
      endpoint = _fixEndpoint(endpoint);
      final url = Uri.parse('$baseUrl$endpoint');
      final headers = await _getHeaders();

      final response = await http.put(
        url,
        headers: headers,
        body: json.encode(data),
      );
      return _handleResponse(response);
    } catch (e) {
      debugPrint('❌ PUT request error: $e');
      rethrow;
    }
  }
  Future<dynamic> delete(String endpoint) async {
    try {
      endpoint = _fixEndpoint(endpoint);
      final url = Uri.parse('$baseUrl$endpoint');
      final headers = await _getHeaders();

      final response = await http.delete(url, headers: headers);
      return _handleResponse(response);
    } catch (e) {
      debugPrint('❌ DELETE request error: $e');
      rethrow;
    }
  }
  Future<Map<String, dynamic>> login(String username, String password) async {
    try {
      final url = Uri.parse('${baseUrl}auth/token/');
      final response = await http.post(
        url,
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'username': username, 'password': password}),
      );

      final decodedBody = safeDecode(response.body);

      if (response.statusCode == 200) {
        if (decodedBody != null && decodedBody['access'] != null) {
          final prefs = await SharedPreferences.getInstance();
          await prefs.setString('accessToken', decodedBody['access']);
          await prefs.setString('refreshToken', decodedBody['refresh'] ?? '');
          return {'success': true, 'data': decodedBody};
        } else {
          return {
            'success': false,
            'error': 'Invalid response format from server',
          };
        }
      } else {
        String errorMessage = 'Login failed: ${response.statusCode}';
        if (decodedBody != null && decodedBody is Map<String, dynamic>) {
          if (decodedBody.containsKey('detail')) {
            errorMessage = decodedBody['detail'];
          } else if (decodedBody.containsKey('non_field_errors')) {
            errorMessage = decodedBody['non_field_errors'][0];
          }
        }
        return {'success': false, 'error': errorMessage};
      }
    } catch (e) {
      debugPrint('❌ Login error: $e');
      return {'success': false, 'error': 'Network error: $e'};
    }
  }
  Future<bool> refreshToken() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final refreshToken = prefs.getString('refreshToken');
      if (refreshToken == null || refreshToken.isEmpty) {
        return false;
      }

      final url = Uri.parse('${baseUrl}auth/token/refresh/');
      final response = await http.post(
        url,
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'refresh': refreshToken}),
      );

      final decodedBody = safeDecode(response.body);

      if (response.statusCode == 200) {
        if (decodedBody != null && decodedBody['access'] != null) {
          await prefs.setString('accessToken', decodedBody['access']);
          return true;
        }
      }

      await prefs.remove('accessToken');
      await prefs.remove('refreshToken');
      return false;
    } catch (e) {
      debugPrint('❌ Token refresh error: $e');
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
  int parseInt(dynamic value, {int defaultValue = 0}) {
    try {
      if (value == null) return defaultValue;
      if (value is int) return value;
      if (value is double) return value.toInt();
      if (value is String) {
        if (value.isEmpty) return defaultValue;
        return int.tryParse(value) ?? defaultValue;
      }
      if (value is Map) {
        if (value.containsKey('id')) {
          return parseInt(value['id'], defaultValue: defaultValue);
        }
      }
      return defaultValue;
    } catch (_) {
      return defaultValue;
    }
  }

  double parseDouble(dynamic value, {double defaultValue = 0.0}) {
    try {
      if (value == null) return defaultValue;
      if (value is double) return value;
      if (value is int) return value.toDouble();
      if (value is String) {
        if (value.isEmpty) return defaultValue;
        return double.tryParse(value) ?? defaultValue;
      }
      if (value is Map) {
        if (value.containsKey('id')) {
          return parseDouble(value['id'], defaultValue: defaultValue);
        }
      }
      return defaultValue;
    } catch (_) {
      return defaultValue;
    }
  }

  String parseString(dynamic value, {String defaultValue = ''}) {
    try {
      if (value == null) return defaultValue;
      if (value is String) return value;
      if (value is num) return value.toString();
      if (value is Map) {
        if (value.containsKey('name')) {
          return parseString(value['name'], defaultValue: defaultValue);
        }
        if (value.containsKey('id')) {
          return parseString(value['id'], defaultValue: defaultValue);
        }
      }
      return defaultValue;
    } catch (_) {
      return defaultValue;
    }
  }
  dynamic getNestedValue(Map<String, dynamic> data, List<String> keys) {
    try {
      dynamic current = data;
      for (String key in keys) {
        if (current is Map<String, dynamic> && current.containsKey(key)) {
          current = current[key];
        } else {
          return null;
        }
      }
      return current;
    } catch (_) {
      return null;
    }
  }
}
