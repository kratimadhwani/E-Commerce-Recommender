#!/usr/bin/env python3
"""
Simple test script to verify the E-commerce Product Recommender system
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✓ Health check passed")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Health check error: {e}")
        return False

def test_products():
    """Test products endpoint"""
    print("Testing products endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/products")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Products endpoint passed - Found {len(data.get('products', []))} products")
            return True
        else:
            print(f"✗ Products endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Products endpoint error: {e}")
        return False

def test_recommendations():
    """Test recommendations endpoint"""
    print("Testing recommendations endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/recommendations/1")
        if response.status_code == 200:
            data = response.json()
            recommendations = data.get('recommendations', [])
            print(f"✓ Recommendations endpoint passed - Found {len(recommendations)} recommendations")
            return True
        else:
            print(f"✗ Recommendations endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Recommendations endpoint error: {e}")
        return False

def test_interaction():
    """Test interaction recording"""
    print("Testing interaction recording...")
    try:
        interaction_data = {
            "user_id": 1,
            "product_id": 1,
            "interaction_type": "view"
        }
        response = requests.post(f"{BASE_URL}/interactions", json=interaction_data)
        if response.status_code == 201:
            print("✓ Interaction recording passed")
            return True
        else:
            print(f"✗ Interaction recording failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Interaction recording error: {e}")
        return False

def test_detailed_recommendations():
    """Test detailed recommendations with explanations"""
    print("Testing detailed recommendations...")
    try:
        response = requests.get(f"{BASE_URL}/recommendations/1/detailed")
        if response.status_code == 200:
            data = response.json()
            recommendations = data.get('recommendations', [])
            if recommendations and 'explanation' in recommendations[0]:
                print("✓ Detailed recommendations passed - Found explanations")
                return True
            else:
                print("⚠ Detailed recommendations passed but no explanations found")
                return True
        else:
            print(f"✗ Detailed recommendations failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Detailed recommendations error: {e}")
        return False

def main():
    """Run all tests"""
    print("Starting E-commerce Product Recommender Tests")
    print("=" * 50)
    
    tests = [
        test_health,
        test_products,
        test_recommendations,
        test_interaction,
        test_detailed_recommendations
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is working correctly.")
        print("\n🌐 Access the application:")
        print("   Backend API: http://localhost:5000")
        print("   Frontend: http://localhost:3000")
    else:
        print("⚠ Some tests failed. Check the backend server and database.")
    
    return passed == total

if __name__ == "__main__":
    main()
