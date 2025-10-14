#!/usr/bin/env python3
"""
Simple test script to verify the chat interface is working
"""

import requests
import json

def test_chat_api():
    """Test the chat API endpoint"""
    url = "http://localhost:8000/api/v1.0/chat/"
    
    # Test data
    test_query = {
        "query": "How many sick leave days do I have?"
    }
    
    try:
        response = requests.post(
            url, 
            json=test_query,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Test Successful!")
            print(f"Response: {data.get('chat', 'No response')}")
            return True
        else:
            print(f"❌ API Test Failed! Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure Django server is running on localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_upload_api():
    """Test the document upload API endpoint"""
    url = "http://localhost:8000/api/v1.0/chat/upload_document/"
    
    try:
        response = requests.post(url)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Document Upload API Test Successful!")
            print(f"Response: {data.get('response', 'No response')}")
            return True
        else:
            print(f"❌ Document Upload API Test Failed! Status: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure Django server is running on localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing RAG Chatbot API...")
    print("=" * 50)
    
    print("\n1. Testing Document Upload API...")
    upload_success = test_upload_api()
    
    print("\n2. Testing Chat API...")
    chat_success = test_chat_api()
    
    print("\n" + "=" * 50)
    if upload_success and chat_success:
        print("🎉 All tests passed! Your chat interface should be working.")
        print("\n📝 Next steps:")
        print("1. Open your browser and go to: http://localhost:8000")
        print("2. You should see the beautiful chat interface")
        print("3. Try asking: 'How many sick leave days do I have?'")
    else:
        print("❌ Some tests failed. Please check the Django server and API configuration.")
