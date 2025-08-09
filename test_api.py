#!/usr/bin/env python3
"""
Test script for AI Architect MVP API
"""

import requests
import json
import time

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing AI Architect MVP API...")
    print("=" * 50)
    
    # Wait a moment for server to start
    time.sleep(2)
    
    # Test health endpoint
    try:
        print("1. Testing health endpoint...")
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running on port 8000")
        return False
    
    # Test floor plan generation
    try:
        print("\n2. Testing floor plan generation...")
        test_data = {
            "width": 12.0,
            "length": 10.0,
            "bedrooms": 2,
            "bathrooms": 1,
            "building_type": "residential"
        }
        
        response = requests.post(f"{base_url}/generate", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Floor plan generation successful!")
            print(f"   Generated {len(result['rooms'])} rooms")
            print(f"   Total area: {result['total_area']}m²")
            print(f"   SVG length: {len(result['svg_content'])} characters")
            
            # Print room details
            print("\n   Room Details:")
            for room in result['rooms']:
                print(f"   - {room['name']}: {room['width']:.1f}m × {room['height']:.1f}m")
            
        else:
            print(f"❌ Floor plan generation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing generation: {e}")
        return False
    
    print("\n🎉 All tests passed! Your AI Architect MVP is working!")
    print(f"🌐 Open your browser to: {base_url}")
    
    return True

if __name__ == "__main__":
    test_api()
