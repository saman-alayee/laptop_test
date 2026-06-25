# tests/task_manager.py
import os

def run():
    """
    Open Windows Task Manager
    """
    try:
        # Use os.system - most reliable
        os.system('start taskmgr')
        return "🖥️ Task Manager opened", True
    except Exception as e:
        try:
            # Alternative: use subprocess
            import subprocess
            subprocess.Popen(['taskmgr.exe'])
            return "🖥️ Task Manager opened", True
        except:
            return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")