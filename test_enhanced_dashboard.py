#!/usr/bin/env python3
"""Comprehensive test script for the enhanced dashboard"""
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

def test_login_system():
    """Test login system"""
    print("=" * 60)
    print("Testing Login System...")
    try:
        from app.login import authenticate, init_db
        init_db()
        result1 = authenticate('admin', 'admin123')
        result2 = authenticate('analyst', 'vote2026')
        result3 = authenticate('admin', 'wrong_password')
        
        if result1 and result2 and not result3:
            print("[PASS] Login system: PASS")
            return True
        else:
            print("[FAIL] Login system: FAIL")
            return False
    except Exception as e:
        print(f"[FAIL] Login system: FAIL - {e}")
        return False

def test_data_files():
    """Test data files"""
    print("=" * 60)
    print("Testing Data Files...")
    try:
        from src.config import RAW_DATA_CSV
        import pandas as pd
        
        df = pd.read_csv(RAW_DATA_CSV)
        constituencies = sorted(df['constituency'].unique())
        years = sorted(df['year'].unique())
        
        print(f"[PASS] Data file loaded: {len(df)} rows")
        print(f"[PASS] Constituencies: {constituencies}")
        print(f"[PASS] Years: {years}")
        print("[PASS] Data files: PASS")
        return True
    except Exception as e:
        print(f"[FAIL] Data files: FAIL - {e}")
        return False

def test_models():
    """Test model loading"""
    print("=" * 60)
    print("Testing Model Loading...")
    try:
        from app.streamlit_app import load_artifacts
        reg_pipe, cls_pipe = load_artifacts()
        
        if reg_pipe is not None:
            print("[PASS] Regressor model: PASS")
        else:
            print("[FAIL] Regressor model: FAIL")
            return False
            
        if cls_pipe is not None:
            print("[PASS] Classifier model: PASS")
        else:
            print("[WARN] Classifier model: Not loaded (optional)")
        
        print("[PASS] Model loading: PASS")
        return True
    except Exception as e:
        print(f"[FAIL] Model loading: FAIL - {e}")
        return False

def test_api_integration():
    """Test API integration"""
    print("=" * 60)
    print("Testing API Integration...")
    try:
        from src.api_update import fetch_weather, update_external_stats
        import pandas as pd
        from src.config import RAW_DATA_CSV
        
        # Test weather API
        weather = fetch_weather(11.0168, 76.9558)
        if weather.get('avg_temp_c') is not None:
            print(f"[PASS] Weather API: PASS (temp: {weather.get('avg_temp_c')}°C)")
        else:
            print("[FAIL] Weather API: FAIL")
            return False
        
        # Test stats update
        df = pd.read_csv(RAW_DATA_CSV)
        test_row = df.iloc[0]
        stats = update_external_stats('Coimbatore North', test_row)
        if stats:
            print("[PASS] Stats update: PASS")
        else:
            print("[FAIL] Stats update: FAIL")
            return False
        
        print("[PASS] API integration: PASS")
        return True
    except Exception as e:
        print(f"[FAIL] API integration: FAIL - {e}")
        return False

def test_features():
    """Test feature functions"""
    print("=" * 60)
    print("Testing Feature Functions...")
    try:
        from src.features import add_population_features, age_group_counts, estimate_new_voters
        import pandas as pd
        from src.config import RAW_DATA_CSV
        
        df = pd.read_csv(RAW_DATA_CSV)
        df_enhanced = add_population_features(df)
        
        if 'new_voters_estimate' in df_enhanced.columns:
            print("[PASS] Population features: PASS")
        else:
            print("[FAIL] Population features: FAIL")
            return False
        
        row = df_enhanced.iloc[0]
        age_counts = age_group_counts(row)
        if len(age_counts) == 4:
            print(f"[PASS] Age groups: PASS ({list(age_counts.keys())})")
        else:
            print("[FAIL] Age groups: FAIL")
            return False
        
        new_voters = estimate_new_voters(100000, 1.5)
        if new_voters > 0:
            print(f"[PASS] New voters calculation: PASS ({new_voters} voters)")
        else:
            print("[FAIL] New voters calculation: FAIL")
            return False
        
        print("[PASS] Feature functions: PASS")
        return True
    except Exception as e:
        print(f"[FAIL] Feature functions: FAIL - {e}")
        return False

def test_historical_data():
    """Test historical data"""
    print("=" * 60)
    print("Testing Historical Data...")
    try:
        from app.streamlit_app import HISTORICAL_RESULTS
        
        print(f"[PASS] Constituencies with data: {len(HISTORICAL_RESULTS)}")
        for const in HISTORICAL_RESULTS.keys():
            years = len(HISTORICAL_RESULTS[const])
            print(f"  - {const}: {years} years")
        
        if len(HISTORICAL_RESULTS) == 5:
            print("[PASS] Historical data: PASS")
            return True
        else:
            print("[FAIL] Historical data: FAIL - Expected 5 constituencies")
            return False
    except Exception as e:
        print(f"[FAIL] Historical data: FAIL - {e}")
        return False

def test_file_structure():
    """Test file structure"""
    print("=" * 60)
    print("Testing File Structure...")
    try:
        required_files = [
            'data/users.db',
            'data/processed',
            'artifacts/turnout_regressor.pkl',
            'artifacts/turnout_classifier.pkl',
            'app/streamlit_app.py',
            'app/login.py',
            'src/api_update.py',
            'src/features.py'
        ]
        
        all_exist = True
        for file_path in required_files:
            path = Path(file_path)
            if path.exists():
                print(f"[PASS] {file_path}: EXISTS")
            else:
                print(f"[FAIL] {file_path}: MISSING")
                all_exist = False
        
        if all_exist:
            print("[PASS] File structure: PASS")
            return True
        else:
            print("[FAIL] File structure: FAIL")
            return False
    except Exception as e:
        print(f"[FAIL] File structure: FAIL - {e}")
        return False

def test_streamlit_app_import():
    """Test Streamlit app can be imported"""
    print("=" * 60)
    print("Testing Streamlit App Import...")
    try:
        from app.streamlit_app import main, load_artifacts, HISTORICAL_RESULTS
        from app.login import login_form, logout_button
        print("[PASS] Streamlit app import: PASS")
        return True
    except Exception as e:
        print(f"[FAIL] Streamlit app import: FAIL - {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("ENHANCED DASHBOARD - COMPREHENSIVE TEST SUITE")
    print("=" * 60 + "\n")
    
    tests = [
        ("Login System", test_login_system),
        ("Data Files", test_data_files),
        ("Model Loading", test_models),
        ("API Integration", test_api_integration),
        ("Feature Functions", test_features),
        ("Historical Data", test_historical_data),
        ("File Structure", test_file_structure),
        ("Streamlit App Import", test_streamlit_app_import),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"[FAIL] {test_name}: ERROR - {e}")
            results.append((test_name, False))
        print()
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
    
    print("=" * 60)
    print(f"Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("[PASS] ALL TESTS PASSED - Dashboard is ready to use!")
        return 0
    else:
        print("[FAIL] SOME TESTS FAILED - Please review the errors above")
        return 1

if __name__ == "__main__":
    sys.exit(main())

