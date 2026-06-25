# -*- mode: python ; coding: utf-8 -*-

import sys
import os

block_cipher = None

# ===== COLLECT ALL FILES =====
a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('assets', 'assets'),
        ('apps', 'apps'),
        ('services', 'services'),
        ('tests', 'tests'),
        ('ui', 'ui'),
    ],
    hiddenimports=[
        # ===== PySide6 Imports =====
        'PySide6',
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        'PySide6.QtSvg',
        'PySide6.QtMultimedia',
        
        # ===== System Libraries =====
        'wmi',
        'psutil',
        'cv2',
        'pygame',
        'mutagen',
        'numpy',                    # <--- ADDED
        'numpy.core',
        'numpy.distutils',
        
        # ===== UI Modules =====
        'ui.dashboard',
        'ui.test_checkboxes',
        'ui.music_player',
        'ui.brand_footer',
        
        # ===== Services Modules =====
        'services.system_info',
        
        # ===== Test Modules =====
        'tests.cpu_test',
        'tests.ram_test',
        'tests.battery_test',
        'tests.camera_test',
        'tests.microphone_test',
        'tests.speaker_test',
        'tests.display_test',
        'tests.keyboard_test',
        'tests.gpu_test',
        'tests.hard_test',
        
        # ===== PDF Generation =====
        'reportlab',
        'reportlab.lib.pagesizes',
        'reportlab.platypus',
        'reportlab.lib.styles',
        'reportlab.lib.colors',
        'reportlab.lib.units',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # ===== Exclude unnecessary modules to reduce size =====
        'tkinter',
        'scipy',
        'matplotlib',
        'test',
        'unittest',
        'pydoc',
        'setuptools',
        'pip',
        # 'numpy',  # <--- REMOVED from excludes
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# ===== PYZ =====
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

# ===== EXE =====
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Amal Test',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/logo/favicon.ico',
)