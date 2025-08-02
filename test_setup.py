#!/usr/bin/env python3
"""
Test setup script to verify all dependencies are properly installed.
"""

import sys
import os

def test_python_version():
    """Test Python version compatibility"""
    print("Testing Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or later is required")
        return False
    else:
        print("✅ Python version is compatible")
        return True

def test_imports():
    """Test importing required packages"""
    packages = [
        ('tkinter', 'GUI framework'),
        ('numpy', 'Array processing'),
        ('czifile', 'CZI file reading'),
        ('tifffile', 'TIFF file writing')
    ]
    
    all_imported = True
    
    for package, description in packages:
        try:
            print(f"Testing {package} ({description})...")
            if package == 'tkinter':
                import tkinter as tk
                # Test basic tkinter functionality
                root = tk.Tk()
                root.withdraw()  # Hide window
                root.destroy()
            else:
                __import__(package)
            print(f"✅ {package} imported successfully")
        except ImportError as e:
            print(f"❌ Failed to import {package}: {e}")
            all_imported = False
        except Exception as e:
            print(f"⚠️  {package} imported but may have issues: {e}")
    
    return all_imported

def test_file_permissions():
    """Test file system permissions"""
    print("\nTesting file system permissions...")
    
    test_file = "test_write_permission.tmp"
    try:
        # Test write permission
        with open(test_file, 'w') as f:
            f.write("test")
        
        # Test read permission
        with open(test_file, 'r') as f:
            content = f.read()
        
        # Clean up
        os.remove(test_file)
        
        print("✅ File system permissions are working")
        return True
        
    except Exception as e:
        print(f"❌ File system permission error: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 50)
    print("CZI to TIF Converter - Setup Test")
    print("=" * 50)
    print()
    
    tests = [
        ("Python Version", test_python_version),
        ("Package Imports", test_imports),
        ("File Permissions", test_file_permissions)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        print("-" * 30)
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("Test Summary:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        emoji = "✅" if result else "❌"
        print(f"{emoji} {test_name}: {status}")
        if not result:
            all_passed = False
    
    print()
    if all_passed:
        print("🎉 All tests passed! Your setup is ready for CZI to TIF conversion.")
    else:
        print("⚠️  Some tests failed. Please install missing dependencies:")
        print("   Run: pip install -r requirements.txt")
        print("   Or use the run_converter.bat file which will install dependencies automatically.")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    main()