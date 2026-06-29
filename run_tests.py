"""
Entry point for running tests
"""
import subprocess
import sys
import os

def run_all_tests():
    """Run all tests"""
    cmd = ["pytest", "features/", "-v", "--tb=short", 
           "--html=reports/report.html", "--self-contained-html",
           "--alluredir=reports/allure-results"]
    subprocess.run(cmd)

def run_smoke_tests():
    """Run smoke tests"""
    cmd = ["pytest", "features/", "-m", "smoke", "-v",
           "--html=reports/smoke-report.html", "--self-contained-html"]
    subprocess.run(cmd)

def run_regression_tests():
    """Run regression tests"""
    cmd = ["pytest", "features/", "-m", "regression", "-v",
           "--html=reports/regression-report.html", "--self-contained-html"]
    subprocess.run(cmd)

def run_parallel_tests(num_workers=4):
    """Run tests in parallel"""
    cmd = ["pytest", "features/", "-v", "-n", str(num_workers),
           "--html=reports/report.html", "--self-contained-html",
           "--alluredir=reports/allure-results"]
    subprocess.run(cmd)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        test_type = sys.argv[1].lower()
        if test_type == "smoke":
            print("Running Smoke Tests...")
            run_smoke_tests()
        elif test_type == "regression":
            print("Running Regression Tests...")
            run_regression_tests()
        elif test_type == "parallel":
            workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
            print(f"Running Tests in Parallel ({workers} workers)...")
            run_parallel_tests(workers)
        else:
            print("Running All Tests...")
            run_all_tests()
    else:
        print("Running All Tests...")
        run_all_tests()
