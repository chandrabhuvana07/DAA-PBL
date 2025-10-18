#!/usr/bin/env python3
"""
Smart Signal Optimizer - Easy Startup Script
Checks dependencies and starts the application
"""

import sys
import subprocess
import os

def check_and_install_deps():
    """Check and install required dependencies"""
    print("🔍 Checking dependencies...")

    required_packages = [
        'flask', 'flask-socketio', 'paho-mqtt', 'numpy', 'requests'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"   ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"   ❌ {package} (missing)")

    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([
                sys.executable, '-m', 'pip', 'install'
            ] + missing_packages)
            print("✅ Dependencies installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies. Please install manually:")
            print(f"   pip install {' '.join(missing_packages)}")
            return False

    return True

def main():
    print("🚦 Smart Signal Optimizer - Easy Startup")
    print("=" * 45)

    # Check if main app file exists
    if not os.path.exists('smart_signal_app.py'):
        print("❌ smart_signal_app.py not found in current directory")
        return

    # Check and install dependencies
    if not check_and_install_deps():
        return

    # Test the planner first
    print("\n🧪 Running quick planner test...")
    try:
        if os.path.exists('test_planner_quick.py'):
            result = subprocess.run([sys.executable, 'test_planner_quick.py'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Planner test passed!")
            else:
                print("⚠️  Planner test had issues, but continuing...")
                print(result.stdout)
    except Exception:
        print("⚠️  Could not run planner test, but continuing...")

    # Start the application
    print("\n🚀 Starting Smart Signal Optimizer...")
    print("   Dashboard will be available at: http://localhost:5000")
    print("   Press Ctrl+C to stop")
    print("-" * 45)

    try:
        # Import and run the app
        from smart_signal_app import main as app_main
        app_main()
    except KeyboardInterrupt:
        print("\n⏹️  Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        print("\n💡 Troubleshooting tips:")
        print("   1. Make sure you're in the correct directory")
        print("   2. Try: pip install flask flask-socketio paho-mqtt numpy requests")
        print("   3. Run directly: python smart_signal_app.py")

if __name__ == '__main__':
    main()
