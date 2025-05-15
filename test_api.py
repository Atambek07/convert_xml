"""
Simple test script for the XML Converter API.
"""
import requests
import json


def test_api():
    """Test the XML Converter API with various scenarios."""
    base_url = "http://localhost:8000/api/convert/"
    
    print("Testing XML Converter API...")
    
    # Test 1: Valid POST request
    test_text = "Hello, this is a test message!"
    headers = {"Content-Type": "application/json"}
    data = {"text": test_text}
    
    try:
        print("\nTEST 1: Valid POST request with text")
        response = requests.post(base_url, headers=headers, data=json.dumps(data))
        print(f"Status code: {response.status_code}")
        print(f"Response content: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("Is the server running?")
    
    # Test 2: POST request without text parameter
    try:
        print("\nTEST 2: POST request without text parameter")
        response = requests.post(base_url, headers=headers, data=json.dumps({}))
        print(f"Status code: {response.status_code}")
        print(f"Response content: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    
    # Test 3: GET request (should be rejected)
    try:
        print("\nTEST 3: GET request (should be rejected)")
        response = requests.get(base_url)
        print(f"Status code: {response.status_code}")
        print(f"Response content: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    test_api()