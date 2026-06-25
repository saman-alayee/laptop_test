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
    Launch HDSentinel_boxed.exe with optimized path finding and error handling
    """
    try:
        # Try multiple possible paths
        possible_paths = [
            resource_path("apps/HDSentinel_boxed.exe"),
            os.path.join(os.getcwd(), "apps", "HDSentinel_boxed.exe"),
            "apps/HDSentinel_boxed.exe",
            "HDSentinel_boxed.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ HDSentinel_boxed.exe not found", False
        
        # Launch with optimized settings
        # CREATE_NO_WINDOW = 0x08000000 (hides console window)
        # CREATE_NEW_PROCESS_GROUP = 0x00000200 (creates new process group)
        creation_flags = 0
        if sys.platform == "win32":
            creation_flags = 0x08000000  # CREATE_NO_WINDOW
        
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=creation_flags
        )
        
        return "🚀 Hard EXE launched successfully", True

    except FileNotFoundError:
        return "❌ HDSentinel_boxed.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== WITH TIMEOUT PROTECTION =====
def run_with_timeout(timeout=5):
    """
    Launch HDSentinel_boxed.exe with timeout protection
    """
    try:
        import time
        start_time = time.time()
        
        # Try multiple paths
        possible_paths = [
            resource_path("apps/HDSentinel_boxed.exe"),
            os.path.join(os.getcwd(), "apps", "HDSentinel_boxed.exe"),
            "apps/HDSentinel_boxed.exe",
            "HDSentinel_boxed.exe",
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return "❌ HDSentinel_boxed.exe not found", False
        
        # Check timeout
        if time.time() - start_time > timeout:
            return "⏱️ Timeout: HDSentinel took too long to launch", False
        
        # Launch
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        subprocess.Popen(
            [exe_path],
            shell=True,
            creationflags=creation_flags
        )
        
        return "🚀 Hard EXE launched successfully", True

    except FileNotFoundError:
        return "❌ HDSentinel_boxed.exe not found", False
    except PermissionError:
        return "❌ Permission denied. Try running as Administrator", False
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ===== COMMON LAUNCHER FUNCTION (RECOMMENDED) =====
def launch_app(exe_name):
    """
    Generic launcher for any EXE in apps folder
    """
    try:
        possible_paths = [
            resource_path(f"apps/{exe_name}"),
            os.path.join(os.getcwd(), "apps", exe_name),
            f"apps/{exe_name}",
            exe_name,
        ]
        
        exe_path = None
        for path in possible_paths:
            if os.path.exists(path):
                exe_path = path
                break
        
        if not exe_path:
            return f"❌ {exe_name} not found", False
        
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        subprocess.Popen([exe_path], shell=True, creationflags=creation_flags)
        
        return f"🚀 {exe_name} launched successfully", True

    except Exception as e:
        return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")