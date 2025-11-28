#!/usr/bin/env python3
"""
Environment Check Script for AI Dial Chat Completions Project
This script verifies that your Python environment is properly set up for AI learning.
"""

import sys
import os
from pathlib import Path

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_section(text):
    """Print a formatted section."""
    print(f"\n📋 {text}")
    print("-" * 60)

def check_python_version():
    """Check Python version."""
    print_section("Python Version Check")
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    print(f"Python Path: {sys.executable}")
    
    if version.major == 3 and version.minor >= 10:
        print("✅ Python version is compatible (3.10+)")
        return True
    else:
        print("⚠️  Python 3.10+ is recommended")
        return False

def check_virtual_environment():
    """Check if running in virtual environment."""
    print_section("Virtual Environment Check")
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    
    if in_venv:
        print(f"✅ Running in virtual environment")
        print(f"   Virtual env path: {sys.prefix}")
        return True
    else:
        print("⚠️  Not running in virtual environment")
        print("   Activate with: source .venv/bin/activate")
        return False

def check_required_packages():
    """Check if required packages are installed."""
    print_section("Required Packages Check")
    
    required_packages = {
        'requests': '2.28.0',
        'aiohttp': '3.13.2',
        'aidial_client': '0.3.0',
    }
    
    all_installed = True
    for package, expected_version in required_packages.items():
        try:
            if package == 'aidial_client':
                import aidial_client
                version = getattr(aidial_client, '__version__', 'unknown')
            else:
                module = __import__(package)
                version = getattr(module, '__version__', 'unknown')
            
            print(f"✅ {package}: {version} (expected: {expected_version})")
        except ImportError:
            print(f"❌ {package}: NOT INSTALLED")
            all_installed = False
    
    return all_installed

def check_project_structure():
    """Check project structure."""
    print_section("Project Structure Check")
    
    project_root = Path(__file__).parent
    required_files = [
        'requirements.txt',
        'README.md',
        'task/app.py',
        'task/constants.py',
        'task/clients/client.py',
        'task/clients/custom_client.py',
        'task/models/conversation.py',
        'task/models/message.py',
        'task/models/role.py',
    ]
    
    all_exist = True
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            all_exist = False
    
    return all_exist

def check_api_key():
    """Check if API key is set."""
    print_section("API Key Check")
    
    api_key = os.getenv('DIAL_API_KEY', '')
    if api_key:
        masked_key = api_key[:8] + '...' + api_key[-4:] if len(api_key) > 12 else '***'
        print(f"✅ DIAL_API_KEY is set: {masked_key}")
        return True
    else:
        print("⚠️  DIAL_API_KEY environment variable is not set")
        print("   Set it with: export DIAL_API_KEY='your-api-key'")
        print("   Or add it to your .env file")
        return False

def check_imports():
    """Check if project modules can be imported."""
    print_section("Project Module Imports Check")
    
    modules_to_check = [
        'task.models.role',
        'task.models.message',
        'task.models.conversation',
        'task.clients.base',
        'task.clients.client',
        'task.clients.custom_client',
    ]
    
    all_imported = True
    for module_name in modules_to_check:
        try:
            __import__(module_name)
            print(f"✅ {module_name}")
        except ImportError as e:
            print(f"❌ {module_name}: {e}")
            all_imported = False
    
    return all_imported

def main():
    """Run all environment checks."""
    print_header("AI Dial Chat Completions - Environment Check")
    
    results = {
        'Python Version': check_python_version(),
        'Virtual Environment': check_virtual_environment(),
        'Required Packages': check_required_packages(),
        'Project Structure': check_project_structure(),
        'API Key': check_api_key(),
        'Module Imports': check_imports(),
    }
    
    print_header("Summary")
    
    all_passed = all(results.values())
    
    for check_name, passed in results.items():
        status = "✅ PASS" if passed else "⚠️  WARNING"
        print(f"{status}: {check_name}")
    
    if all_passed:
        print("\n🎉 All checks passed! Your environment is ready for AI learning!")
    else:
        print("\n⚠️  Some checks had warnings. Review the output above.")
    
    print("\n" + "=" * 60)
    print("Next Steps:")
    print("1. Activate virtual environment: source .venv/bin/activate")
    print("2. Set your API key: export DIAL_API_KEY='your-key'")
    print("3. Run the app: python -m task.app")
    print("=" * 60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())

