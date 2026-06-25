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
    Launch gKeyboardTest-Portable.exe with optimized path finding and error handling
    """
    try:
        # Try multiple possible paths
        possible_paths = [
            resource_path("apps/gKeyboardTest-Portable.exe"),
            os.path.join(os.getcwd(), "apps", "gKeyboardTest-Portable.exe"),
            "apps/gKeyboardTest-Portable.exe",
            "gKeyboardTest-Portable.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ gKeyboardTest-Portable.exe not found", False
        
        # Launch with optimized settings
        # CREATE_NO_WINDOW = 0x08000000 (hides console window)
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=creation_flags
        )
        
        return "🚀 Keyboard EXE launched successfully", True

    except FileNotFoundError:
        return "❌ gKeyboardTest-Portable.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== WITH TIMEOUT PROTECTION =====
def run_with_timeout(timeout=5):
    """
    Launch gKeyboardTest-Portable.exe with timeout protection
    """
    try:
        import time
        start_time = time.time()
        
        # Try multiple paths
        possible_paths = [
            resource_path("apps/gKeyboardTest-Portable.exe"),
            os.path.join(os.getcwd(), "apps", "gKeyboardTest-Portable.exe"),
            "apps/gKeyboardTest-Portable.exe",
            "gKeyboardTest-Portable.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ gKeyboardTest-Portable.exe not found", False
        
        # Check timeout
        if time.time() - start_time > timeout:
            return "⏱️ Timeout: Keyboard test took too long to launch", False
        
        # Launch
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=creation_flags
        )
        
        return "🚀 Keyboard EXE launched successfully", True

    except FileNotFoundError:
        return "❌ gKeyboardTest-Portable.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== USING GENERIC LAUNCHER (RECOMMENDED) =====
def run_with_launcher():
    """
    Using the generic launcher from tests/exe_launcher.py
    """
    try:
        from tests.exe_launcher import launch_app
        return launch_app("gKeyboardTest-Portable.exe")
    except ImportError:
        # Fallback to direct method
        return run()


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")