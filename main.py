import sys
import os
import ctypes
from PySide6.QtWidgets import QApplication, QMessageBox
from PySide6.QtCore import QTimer
from ui.dashboard import Dashboard


def is_admin():
    """Check if running as administrator"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        return False


def run_as_admin():
    """Restart the program with admin privileges"""
    try:
        ctypes.windll.shell32.ShellExecuteW(
            None, 
            "runas", 
            sys.executable, 
            " ".join(sys.argv), 
            None, 
            1
        )
        return True
    except:
        return False


def show_admin_dialog():
    """Show dialog asking for admin privileges"""
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Question)
    msg.setWindowTitle("Administrator Required")
    msg.setText("Some features require administrator privileges.")
    msg.setInformativeText("Do you want to restart the program as administrator?")
    msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
    
    if msg.exec() == QMessageBox.Yes:
        if run_as_admin():
            sys.exit(0)
    else:
        # Continue without admin
        pass


if __name__ == "__main__":
    # Create QApplication first
    app = QApplication(sys.argv)
    
    # Check if running as admin
    if not is_admin():
        # Show dialog after app is created
        QTimer.singleShot(100, show_admin_dialog)
    
    # Create and show window
    window = Dashboard()
    window.show()
    
    sys.exit(app.exec())