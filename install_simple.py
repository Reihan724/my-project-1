import sys
import subprocess

def install_package(package):
    """نصب پکیج با pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--prefer-binary", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")
        return False

def main():
    # لیست پکیج‌های مورد نیاز
    packages = [
        "pandas",
        "numpy", 
        "scikit-learn",
        "matplotlib",
        "seaborn"
    ]
    
    print("📦 Installing required packages...")
    print("=" * 50)
    
    success_count = 0
    for package in packages:
        print(f"\nInstalling {package}...")
        if install_package(package):
            success_count += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Installation summary: {success_count}/{len(packages)} packages installed")
    
    # تست پکیج‌های نصب شده
    if success_count > 0:
        print("\n🧪 Testing installed packages...")
        try:
            if "pandas" in packages[:success_count]:
                import pandas as pd
                print(f"✅ pandas version: {pd.__version__}")
        except ImportError:
            print("❌ pandas not available")

if __name__ == "__main__":
    main()