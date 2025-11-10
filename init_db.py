#!/usr/bin/env python3
"""Initialize the users database"""
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

# Import directly from the file
import importlib.util
spec = importlib.util.spec_from_file_location("login", PROJECT_ROOT / "app" / "login.py")
login_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(login_module)
init_db = login_module.init_db

if __name__ == "__main__":
    init_db()
    print("Users database initialized successfully!")
    print("Default accounts:")
    print("  - admin / admin123")
    print("  - analyst / vote2026")

