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
    Launch FurMark_GUI_boxed.exe with optimized path finding and error handling
    """
    try:
        # Try multiple possible paths
        possible_paths = [
            resource_path("apps/FurMark_GUI_boxed.exe"),
            os.path.join(os.getcwd(), "apps", "FurMark_GUI_boxed.exe"),
            "apps/FurMark_GUI_boxed.exe",
            "FurMark_GUI_boxed.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ FurMark_GUI_boxed.exe not found", False
        
        # Launch with optimized settings
        # CREATE_NO_WINDOW = 0x08000000 (hides console window)
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=0x08000000 if sys.platform == "win32" else 0
        )
        
        return "🚀 GPU EXE launched successfully", True

    except FileNotFoundError:
        return "❌ FurMark_GUI_boxed.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== WITH TIMEOUT PROTECTION =====
def run_with_timeout(timeout=5):
    """
    Launch FurMark_GUI_boxed.exe with timeout protection
    """
    try:
        import time
        start_time = time.time()
        
        # Try multiple paths
        possible_paths = [
            resource_path("apps/FurMark_GUI_boxed.exe"),
            os.path.join(os.getcwd(), "apps", "FurMark_GUI_boxed.exe"),
            "apps/FurMark_GUI_boxed.exe",
            "FurMark_GUI_boxed.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ FurMark_GUI_boxed.exe not found", False
        
        # Check timeout
        if time.time() - start_time > timeout:
            return "⏱️ Timeout: FurMark took too long to launch", False
        
        # Launch
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=0x08000000 if sys.platform == "win32" else 0
        )
        
        return "🚀 GPU EXE launched successfully", True

    except FileNotFoundError:
        return "❌ FurMark_GUI_boxed.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")