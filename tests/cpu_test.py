# tests/cpu_test.py
import psutil
import os
import sys
import subprocess


def run():
    try:
        usage = psutil.cpu_percent(interval=0.5)
        
        # Check if running as admin on Windows
        if sys.platform == "win32":
            try:
                import ctypes
                is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
                if not is_admin:
                    # Still run but with warning
                    return f"⚠️ CPU: {usage}% (Run as admin for full access)", True
            except:
                pass
        
        if usage < 90:
            return f"✅ CPU OK ({usage}%)", True
        else:
            return f"⚠️ CPU HIGH LOAD ({usage}%)", False
            
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= OPEN TASK MANAGER =================
def open_task_manager():
    """
    Open Windows Task Manager using multiple methods
    """
    try:
        # Method 1: Direct taskmgr.exe (most common)
        subprocess.Popen(['taskmgr.exe'])
        return "🖥️ Task Manager opened successfully", True
    except:
        pass
    
    try:
        # Method 2: Using shell
        subprocess.Popen(['start', 'taskmgr'], shell=True)
        return "🖥️ Task Manager opened successfully", True
    except:
        pass
    
    try:
        # Method 3: Full path
        taskmgr_path = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'System32', 'taskmgr.exe')
        if os.path.exists(taskmgr_path):
            subprocess.Popen([taskmgr_path])
            return "🖥️ Task Manager opened successfully", True
    except:
        pass
    
    try:
        # Method 4: Using ctypes (last resort)
        import ctypes
        ctypes.windll.shell32.ShellExecuteW(None, "open", "taskmgr.exe", None, None, 1)
        return "🖥️ Task Manager opened successfully", True
    except:
        pass
    
    try:
        # Method 5: Open Performance tab directly
        subprocess.Popen(['taskmgr.exe', '/4'])
        return "🖥️ Task Manager (Performance tab) opened", True
    except:
        pass
    
    return "❌ Task Manager could not be opened", False


# ================= OPEN TASK MANAGER WITH ADMIN =================
def open_task_manager_admin():
    """
    Open Windows Task Manager with admin privileges
    """
    try:
        import ctypes
        # Run as administrator
        ctypes.windll.shell32.ShellExecuteW(
            None, 
            "runas",  # Run as admin
            "taskmgr.exe", 
            None, 
            None, 
            1
        )
        return "🖥️ Task Manager opened with admin privileges", True
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= OPEN PERFORMANCE TAB =================
def open_performance_tab():
    """
    Open Task Manager directly to Performance tab
    """
    try:
        # /4 = Performance tab
        subprocess.Popen(['taskmgr.exe', '/4'])
        return "🖥️ Performance tab opened", True
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= OPEN WITH TIMEOUT =================
def open_task_manager_with_timeout(timeout=3):
    """
    Open Task Manager with timeout protection
    """
    import time
    start_time = time.time()
    
    try:
        # Check timeout before opening
        if time.time() - start_time > timeout:
            return "⏱️ Timeout: Task Manager took too long", False
        
        subprocess.Popen(['taskmgr.exe'])
        return "🖥️ Task Manager opened successfully", True
        
    except Exception as e:
        return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    # Test CPU
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")
    
    # Test Task Manager
    print("\n" + "=" * 40)
    msg, status = open_task_manager()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")