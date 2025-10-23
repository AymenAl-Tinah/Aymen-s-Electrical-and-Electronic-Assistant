#!/usr/bin/env python3
"""
Simple startup script for Electronic Component Analysis System
"""

import subprocess
import sys
import os

def main():
    print("=" * 60)
    print("ELECTRONIC COMPONENT ANALYSIS SYSTEM")
    print("=" * 60)
    print("")
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("[ERROR] app.py not found!")
        print("[INFO] Please run this script from the project directory")
        input("Press Enter to exit...")
        return
    
    # Check if config.py exists
    if not os.path.exists("config.py"):
        print("[ERROR] config.py not found!")
        print("[INFO] Please ensure config.py exists")
        input("Press Enter to exit...")
        return
    
    print("[INFO] Starting the application...")
    print("[INFO] The server will show API status with GREEN/RED flags")
    print("")
    print("After starting:")
    print("1. Check the API status in the console")
    print("2. If RED FLAG: Add your API key to config.py")
    print("3. If GREEN FLAG: Open http://localhost:5000")
    print("")
    print("=" * 60)
    
    try:
        # Run the Flask app
        subprocess.run([sys.executable, "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n[INFO] Server stopped by user")
    except Exception as e:
        print(f"\n[ERROR] Failed to start server: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
