from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QFrame,
    QTextEdit, QGridLayout
)

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont, QFontDatabase, QIcon

from services.system_info import get_system_info, format_system_info
from ui.test_checkboxes import ChecklistPanel
from ui.music_player import MusicPlayer
from ui.brand_footer import BrandFooter

import sys
import os


class TestRunner(QThread):
    """Thread for running tests with lazy loading"""
    progress = Signal(str)

    def __init__(self, test_name=None, skip_gpu=False):
        super().__init__()
        self.test_name = test_name
        self.skip_gpu = skip_gpu
        self._test_cache = {}
        
        self.test_map = {
            "cpu": ("cpu_test", "🚀 CPU"),
            "ram": ("ram_test", "🧠 RAM"),
            "battery": ("battery_test", "🔋 Battery"),
            "camera": ("camera_test", "📷 Camera"),
            "microphone": ("microphone_test", "🎤 Microphone"),
            "speaker": ("speaker_test", "🔊 Speaker"),
            "display": ("display_test", "🖥 LCD"),
            "keyboard": ("keyboard_test", "⌨️ Keyboard"),
            "gpu": ("gpu_test", "🎮 GPU"),
            "hard": ("hard_test", "💾 Hard"),
            "taskmanager": ("task_manager", "🖥️ Task Manager"),
        }
    
    def _load_test(self, module_name):
        if module_name not in self._test_cache:
            module = __import__(f'tests.{module_name}', fromlist=['run'])
            self._test_cache[module_name] = module
        return self._test_cache[module_name]
    
    def _run_single_test(self, module_name, display_name):
        try:
            module = self._load_test(module_name)
            msg, ok = module.run()
            if ok:
                return f"✅ {display_name} PASSED\n   {msg}"
            else:
                return f"❌ {display_name} FAILED\n   {msg}"
        except Exception as e:
            return f"❌ {display_name} ERROR: {str(e)}"

    def run(self):
        self.progress.emit("=" * 50)
        
        if self.test_name and self.test_name in self.test_map:
            module_name, display_name = self.test_map[self.test_name]
            self.progress.emit(f"▶️ Running {display_name}...")
            result = self._run_single_test(module_name, display_name)
            self.progress.emit(result)
        else:
            if self.skip_gpu:
                self.progress.emit("🔄 RUNNING ALL TESTS (SKIPPING GPU)...")
            else:
                self.progress.emit("🔄 RUNNING ALL TESTS...")
            self.progress.emit("=" * 50)
            
            for test_key, (module_name, display_name) in self.test_map.items():
                if self.skip_gpu and test_key == "gpu":
                    self.progress.emit(f"\n⏭️ SKIPPING {display_name}...")
                    continue
                    
                self.progress.emit(f"\n▶️ Running {display_name}...")
                result = self._run_single_test(module_name, display_name)
                self.progress.emit(result)
            
            self.progress.emit("\n" + "=" * 50)
            if self.skip_gpu:
                self.progress.emit("✅ ALL TESTS COMPLETED (GPU SKIPPED)!")
            else:
                self.progress.emit("✅ ALL TESTS COMPLETED!")
        
        self.progress.emit("=" * 50)


class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        # ================= SET WINDOW ICON =================
        self._set_window_icon()

        # ================= OPTIMIZATION: Fixed size for speed =================
        self.setFixedSize(1366, 768)
        self.setWindowTitle("Amal Stock")
        self.setAttribute(Qt.WA_DeleteOnClose, True)
        
        # ================= FONT (Lazy load) =================
        self._load_font()

        # ================= STYLES =================
        self.setStyleSheet(self.global_style())

        # ================= MAIN LAYOUT =================
        main_layout = QHBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)

        # ================= COLUMN 1: SYSTEM =================
        self.col_system = self.create_panel()
        sys_layout = QVBoxLayout()
        sys_layout.setContentsMargins(15, 15, 15, 15)

        title_sys = QLabel("SYSTEM INFORMATION")
        title_sys.setStyleSheet(self.title_style())

        self.info_label = QLabel()
        self.info_label.setAlignment(Qt.AlignTop)
        self.info_label.setWordWrap(True)
        self.info_label.setStyleSheet(self.card_style())

        sys_layout.addWidget(title_sys)
        sys_layout.addWidget(self.info_label)

        # ===== CONTACT / BRAND INFO FOOTER =====
        self.brand_footer = BrandFooter()
        sys_layout.addWidget(self.brand_footer)

        sys_layout.addStretch()
        self.col_system.setLayout(sys_layout)

        # ================= COLUMN 2: TESTS =================
        self.col_tests = self.create_panel()
        test_layout = QVBoxLayout()
        test_layout.setContentsMargins(15, 15, 15, 15)

        title_test = QLabel("DIAGNOSTIC TESTS")
        title_test.setStyleSheet(self.title_style())
        test_layout.addWidget(title_test)

        # ========== BUTTON GRID (2 Columns) ==========
        button_grid = QGridLayout()
        button_grid.setSpacing(8)
        button_grid.setContentsMargins(0, 5, 0, 5)

        buttons = [
            ("🚀 CPU", "cpu"),
            ("🖥️ Task Manager", "taskmanager"),
            ("🧠 RAM", "ram"),
            ("🔋 Battery", "battery"),
            ("📷 Camera", "camera"),
            ("🎤 Microphone", "microphone"),
            ("🔊 Speaker", "speaker"),
            ("🖥 LCD", "display"),
            ("⌨️ Keyboard", "keyboard"),
            ("🎮 GPU", "gpu"),
            ("💾 Hard", "hard"),
        ]

        row, col = 0, 0
        for text, test_key in buttons:
            btn = self.icon_button(text, test_key)
            button_grid.addWidget(btn, row, col)
            col += 1
            if col >= 2:
                col = 0
                row += 1

        test_layout.addLayout(button_grid)

        # ========== RUN ALL TESTS BUTTON (WITHOUT GPU) ==========
        run_all_layout = QHBoxLayout()
        run_all_layout.addStretch()
        
        self.run_all_btn = QPushButton("▶️ RUN ALL TESTS")
        self.run_all_btn.setStyleSheet("""
            QPushButton {
                background-color: #00d4ff;
                color: #0b0f14;
                border: none;
                padding: 12px 30px;
                border-radius: 10px;
                font-weight: bold;
                font-size: 14px;
                margin: 8px 0;
            }
            QPushButton:hover {
                background-color: #00e5ff;
            }
            QPushButton:pressed {
                background-color: #00bcd4;
            }
            QPushButton:disabled {
                background-color: #2a3a50;
                color: #6a7a8a;
            }
        """)
        self.run_all_btn.clicked.connect(self.run_all_tests)
        
        run_all_layout.addWidget(self.run_all_btn)
        run_all_layout.addStretch()
        
        test_layout.addLayout(run_all_layout)

        # ================= LOG =================
        title_log = QLabel("TEST RESULTS")
        title_log.setStyleSheet(self.title_style())

        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setStyleSheet(self.log_style())
        self.log_box.setMinimumHeight(140)

        test_layout.addWidget(title_log)
        test_layout.addWidget(self.log_box)

        # ================= MUSIC PLAYER =================
        self.music_player = MusicPlayer()
        self.music_player.setMinimumHeight(120)
        test_layout.addWidget(self.music_player)

        test_layout.addStretch()
        self.col_tests.setLayout(test_layout)

        # ================= COLUMN 3: CHECKLIST =================
        self.col_check = self.create_panel()
        check_layout = QVBoxLayout()
        check_layout.setContentsMargins(15, 15, 15, 15)

        title_check = QLabel("TEST CHECKLIST")
        title_check.setStyleSheet(self.title_style())

        self.check_panel = ChecklistPanel()

        check_layout.addWidget(title_check)
        check_layout.addWidget(self.check_panel)
        self.col_check.setLayout(check_layout)

        # ================= ADD COLUMNS =================
        main_layout.addWidget(self.col_system, 3)
        main_layout.addWidget(self.col_tests, 3)
        main_layout.addWidget(self.col_check, 2)

        self.setLayout(main_layout)

        # ================= LOAD SYSTEM INFO =================
        self.load_system_info()
        
        # Thread variables
        self.test_runner = None

    # ================= SET WINDOW ICON =================
    def _set_window_icon(self):
        """Set the window icon for the taskbar and title bar"""
        try:
            icon_path = self.resource_path("assets/logo/favicon.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except:
            pass

    # ================= RESOURCE PATH =================
    def resource_path(self, relative_path):
        """Get absolute path to resource, works for dev and for PyInstaller"""
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    # ================= FONT LOADER =================
    def _load_font(self):
        try:
            font_path = self.resource_path("assets/fonts/Roboto.ttf")
            font_id = QFontDatabase.addApplicationFont(font_path)
            if font_id != -1:
                family = QFontDatabase.applicationFontFamilies(font_id)[0]
                self.setFont(QFont(family, 10))
            else:
                self.setFont(QFont("Segoe UI", 10))
        except:
            self.setFont(QFont("Segoe UI", 10))

    # ================= STYLES =================
    def global_style(self):
        return """
        QWidget {
            background-color: #0b0f14;
            color: #e6e6e6;
            font-size: 13px;
        }
        QScrollBar:vertical {
            background-color: #0b0f14;
            width: 10px;
            border-radius: 5px;
        }
        QScrollBar::handle:vertical {
            background-color: #1a2a3a;
            border-radius: 5px;
            min-height: 20px;
        }
        QScrollBar::handle:vertical:hover {
            background-color: #2a3a50;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        """

    def title_style(self):
        return """
        font-size: 15px;
        font-weight: bold;
        color: #00e5ff;
        padding: 6px 0;
        letter-spacing: 1px;
        """

    def card_style(self):
        return """
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.06);
        padding: 12px;
        border-radius: 10px;
        """

    def log_style(self):
        return """
        background-color: #0f141c;
        border: 1px solid #1f2a3a;
        padding: 10px;
        border-radius: 10px;
        color: #d0d0d0;
        font-family: 'Consolas', monospace;
        font-size: 12px;
        """

    def icon_button(self, text, test_key):
        btn = QPushButton(text)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setMinimumHeight(48)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #141c2b;
                color: #e6e6e6;
                border: 1px solid #263445;
                border-radius: 8px;
                font-weight: 500;
                font-size: 13px;
                padding: 8px 5px;
                text-align: center;
            }
            QPushButton:hover {
                background-color: #1c2a3d;
                border: 1px solid #00e5ff;
                color: #00e5ff;
            }
            QPushButton:pressed {
                background-color: #0f1722;
                border: 1px solid #00bcd4;
            }
        """)
        btn.clicked.connect(lambda: self.run_single_test(test_key))
        return btn

    def create_panel(self):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: rgba(255,255,255,0.02);
                border: 1px solid rgba(255,255,255,0.04);
                border-radius: 12px;
            }
        """)
        return frame

    # ================= SYSTEM INFO =================
    def load_system_info(self):
        info = get_system_info()
        self.info_label.setText(format_system_info(info))

    # ================= LOG =================
    def log(self, text):
        self.log_box.append(text)

    # ================= RUN SINGLE TEST =================
    def run_single_test(self, test_key):
        self.run_all_btn.setEnabled(False)
        self.run_all_btn.setText("⏳ RUNNING...")
        
        self.test_runner = TestRunner(test_name=test_key)
        self.test_runner.progress.connect(self.log)
        self.test_runner.finished.connect(self.on_tests_finished)
        self.test_runner.start()

    # ================= RUN ALL TESTS =================
    def run_all_tests(self):
        self.run_all_btn.setEnabled(False)
        self.run_all_btn.setText("⏳ RUNNING...")
        
        self.log_box.clear()
        
        self.test_runner = TestRunner(test_name=None, skip_gpu=True)
        self.test_runner.progress.connect(self.log)
        self.test_runner.finished.connect(self.on_tests_finished)
        self.test_runner.start()

    def on_tests_finished(self):
        self.run_all_btn.setEnabled(True)
        self.run_all_btn.setText("▶️ RUN ALL TESTS")
        self.test_runner = None