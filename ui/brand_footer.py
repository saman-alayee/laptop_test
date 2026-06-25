from PySide6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

import sys
import os


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class BrandFooter(QFrame):
    """
    Brand/Contact footer widget for the bottom of panels
    Displays logo, brand name, and contact information
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        self.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 transparent, stop:1 rgba(0, 212, 255, 0.05));
                border: 1px solid rgba(0, 212, 255, 0.08);
                border-radius: 10px;
                padding: 2px;
                margin-top: 8px;
            }
        """)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(12, 10, 12, 10)
        main_layout.setSpacing(6)

        # ===== Logo & Name row =====
        top_row = QHBoxLayout()
        top_row.setSpacing(10)
        top_row.setAlignment(Qt.AlignCenter)

        # Logo icon - Load from image file (takes ~50% of space)
        self.logo_icon = QLabel()
        self.logo_icon.setFixedSize(80, 80)  # Larger size for 50% space
        self.logo_icon.setStyleSheet("""
            background: transparent;
            border: none;
        """)
        self.logo_icon.setAlignment(Qt.AlignCenter)
        self.logo_icon.setScaledContents(True)  # Allow scaling to fill
        
        # Try to load logo from assets
        logo_paths = [
            resource_path("assets/logo/logo_app.png"),
            resource_path("assets/logo.png"),
            resource_path("assets/icons/logo.png"),
        ]
        
        logo_loaded = False
        for path in logo_paths:
            if os.path.exists(path):
                pixmap = QPixmap(path)
                if not pixmap.isNull():
                    # Scale to fit the label size
                    scaled_pixmap = pixmap.scaled(
                        80, 80,
                        Qt.KeepAspectRatio,
                        Qt.SmoothTransformation
                    )
                    self.logo_icon.setPixmap(scaled_pixmap)
                    logo_loaded = True
                    break
        
        # Fallback to emoji if no image found
        if not logo_loaded:
            self.logo_icon.setText("🖥️")
            self.logo_icon.setStyleSheet("""
                font-size: 50px;
                background: transparent;
                border: none;
            """)
        
        top_row.addWidget(self.logo_icon, 1)  # Give 50% space to logo

        # Brand name with larger font
        self.brand_name = QLabel("Amal Stock")
        self.brand_name.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #e6e6e6;
            background: transparent;
            border: none;
            letter-spacing: 1px;
        """)
        self.brand_name.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        top_row.addWidget(self.brand_name, 1)  # Give 50% space to name

        top_row.addStretch()
        main_layout.addLayout(top_row)

        # ===== Contact info row =====
        contact_layout = QHBoxLayout()
        contact_layout.setSpacing(12)
        contact_layout.setAlignment(Qt.AlignCenter)

        # Phone
        self.phone_icon = QLabel("📞")
        self.phone_icon.setStyleSheet("""
            font-size: 13px;
            background: transparent;
            border: none;
        """)
        contact_layout.addWidget(self.phone_icon)

        self.phone_label = QLabel("+971561600678")
        self.phone_label.setStyleSheet("""
            font-size: 12px;
            color: #b0bec5;
            background: transparent;
            border: none;
        """)
        contact_layout.addWidget(self.phone_label)

        contact_layout.addStretch()
        main_layout.addLayout(contact_layout)

        self.setLayout(main_layout)

    # ================= SETTER METHODS =================
    
    def set_brand_name(self, name):
        """Set the brand name text"""
        self.brand_name.setText(name)
    
    def set_phone(self, phone):
        """Set the phone number"""
        self.phone_label.setText(phone)
    
    def set_logo(self, logo_text):
        """Set the logo icon (emoji or text)"""
        self.logo_icon.setText(logo_text)
        self.logo_icon.setStyleSheet("""
            font-size: 50px;
            background: transparent;
            border: none;
        """)
    
    def set_logo_image(self, image_path):
        """Set logo from image file"""
        if os.path.exists(image_path):
            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(
                    80, 80,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
                self.logo_icon.setPixmap(scaled_pixmap)
                self.logo_icon.setText("")  # Clear text
    
    def set_logo_size(self, width, height):
        """Set custom logo size"""
        self.logo_icon.setFixedSize(width, height)
        # Reload and rescale image if exists
        current_pixmap = self.logo_icon.pixmap()
        if current_pixmap and not current_pixmap.isNull():
            scaled = current_pixmap.scaled(
                width, height,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.logo_icon.setPixmap(scaled)
    
    def set_brand_color(self, color):
        """Set the brand name color"""
        self.brand_name.setStyleSheet(f"""
            font-size: 18px;
            font-weight: bold;
            color: {color};
            background: transparent;
            border: none;
            letter-spacing: 1px;
        """)