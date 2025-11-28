#!/usr/bin/env python3
"""
Script to fetch and display available DIAL AI models.
This helps you find the model deployment names to use in your application.
"""

import requests
import json
import os
import sys
from typing import Optional

DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com/openai/models"


def get_models(api_key: Optional[str] = None) -> dict:
    """
    Fetch available models from DIAL API.
    
    Args:
        api_key: Optional API key. If not provided, uses DIAL_API_KEY env var.
    
    Returns:
        Dictionary with models data or error information.
    """
    if api_key is None:
        api_key = os.getenv('DIAL_API_KEY', '')
    
    headers = {}
    if api_key:
        headers['api-key'] = api_key
    
    try:
        print(f"🔍 Fetching models from: {DIAL_ENDPOINT}")
        print(f"📡 Using API key: {'✅ Set' if api_key else '❌ Not set (may still work)'}\n")
        
        response = requests.get(DIAL_ENDPOINT, headers=headers, timeout=10)
        
        if response.status_code == 200:
            return {
                'success': True,
                'data': response.json(),
                'status_code': response.status_code
            }
        else:
            return {
                'success': False,
                'error': f"HTTP {response.status_code}: {response.text}",
                'status_code': response.status_code
            }
    except requests.exceptions.ConnectionError:
        return {
            'success': False,
            'error': "Connection failed. Make sure you're connected to EPAM VPN."
        }
    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': "Request timed out. Check your network connection."
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Unexpected error: {str(e)}"
        }


def display_models(models_data: dict):
    """Display models in a readable format."""
    if not models_data.get('success'):
        print(f"❌ Error: {models_data.get('error', 'Unknown error')}")
        return
    
    data = models_data['data']
    
    # Handle different response formats
    if 'data' in data:
        models = data['data']
    elif isinstance(data, list):
        models = data
    else:
        models = [data]
    
    print("=" * 70)
    print("🤖 Available DIAL AI Models")
    print("=" * 70)
    print()
    
    if not models:
        print("⚠️  No models found in response.")
        print(f"Raw response: {json.dumps(data, indent=2)}")
        return
    
    for i, model in enumerate(models, 1):
        model_id = model.get('id', 'Unknown')
        model_name = model.get('name', model_id)
        deployment_name = model.get('deployment_name', model_id)
        
        print(f"{i}. Model: {model_name}")
        print(f"   ID: {model_id}")
        
        # Deployment name is what you use in the API endpoint
        if 'deployment_name' in model:
            print(f"   📌 Deployment Name (use this): {deployment_name}")
        
        # Show other useful fields
        if 'object' in model:
            print(f"   Type: {model['object']}")
        
        if 'created' in model:
            print(f"   Created: {model['created']}")
        
        print()
    
    print("=" * 70)
    print("💡 Usage Tip:")
    print("   Use the 'Deployment Name' in your API calls:")
    print("   POST https://ai-proxy.lab.epam.com/openai/deployments/{deployment_name}/chat/completions")
    print("=" * 70)


def main():
    """Main function."""
    print("\n" + "=" * 70)
    print("  DIAL AI Models Fetcher")
    print("=" * 70 + "\n")
    
    # Check if API key is set
    api_key = os.getenv('DIAL_API_KEY', '')
    if not api_key:
        print("⚠️  Warning: DIAL_API_KEY environment variable is not set.")
        print("   Some endpoints may require authentication.")
        print("   Set it with: export DIAL_API_KEY='your-api-key'\n")
    
    # Fetch models
    result = get_models()
    
    # Display results
    display_models(result)
    
    # Save to file if successful
    if result.get('success'):
        output_file = 'available_models.json'
        with open(output_file, 'w') as f:
            json.dump(result['data'], f, indent=2)
        print(f"\n💾 Models data saved to: {output_file}")
    
    print()
    return 0 if result.get('success') else 1


if __name__ == '__main__':
    sys.exit(main())

