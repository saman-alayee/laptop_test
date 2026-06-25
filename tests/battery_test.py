import os
import subprocess
import sys


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


def run():
    """
    Launch BatteryInfoView.exe with optimized path finding and error handling
    """
    try:
        # Try multiple possible paths
        possible_paths = [
            resource_path("apps/BatteryInfoView.exe"),
            os.path.join(os.getcwd(), "apps", "BatteryInfoView.exe"),
            "apps/BatteryInfoView.exe",
            "BatteryInfoView.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ BatteryInfoView.exe not found", False
        
        # Launch with optimized settings
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        )
        
        return "🚀 BatteryInfoView launched successfully", True

    except FileNotFoundError:
        return "❌ BatteryInfoView.exe not found", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== OPTIMIZED VERSION WITH TIMEOUT =====
def run_with_timeout(timeout=5):
    """
    Launch BatteryInfoView.exe with timeout protection
    """
    try:
        import time
        start_time = time.time()
        
        # Try multiple paths
        possible_paths = [
            resource_path("apps/BatteryInfoView.exe"),
            os.path.join(os.getcwd(), "apps", "BatteryInfoView.exe"),
            "apps/BatteryInfoView.exe",
            "BatteryInfoView.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ BatteryInfoView.exe not found", False
        
        # Check timeout
        if time.time() - start_time > timeout:
            return "⏱️ Timeout: BatteryInfoView.exe took too long", False
        
        # Launch
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
        )
        
        return "🚀 BatteryInfoView launched successfully", True

    except FileNotFoundError:
        return "❌ BatteryInfoView.exe not found", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")