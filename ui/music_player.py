from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QSlider
)
from PySide6.QtCore import Qt, QTimer

import pygame
import os
import sys


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class MusicPlayer(QWidget):
    """Simple music player with a fixed song"""
    
    def __init__(self):
        super().__init__()
        
        # Initialize pygame mixer
        try:
            pygame.mixer.init()
        except:
            pass
        
        self.current_file = None
        self.is_playing = False
        self.is_paused = False
        
        self.setup_ui()
        
        # Timer for updating playback position
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_position)
        self.timer.setInterval(1000)
        
        # Load default song
        self.load_default_song()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(6)
        layout.setContentsMargins(10, 8, 10, 10)
        
        # ===== Controls in one row =====
        controls = QHBoxLayout()
        controls.setSpacing(10)
        controls.setContentsMargins(0, 5, 0, 5)
        
        # Play button (circular and larger)
        self.btn_play = QPushButton("▶")
        self.btn_play.setFixedSize(45, 45)
        self.btn_play.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #00d4ff, stop:1 #00e5ff);
                color: #0b0f14;
                border: none;
                border-radius: 22px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #00e5ff, stop:1 #00f0ff);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #00bcd4, stop:1 #00d4ff);
            }
            QPushButton:disabled {
                background: #2a3a50;
                color: #4a5a6a;
            }
        """)
        self.btn_play.clicked.connect(self.play_pause)
        self.btn_play.setToolTip("Play / Pause")
        
        # Stop button (circular smaller)
        self.btn_stop = QPushButton("⏹")
        self.btn_stop.setFixedSize(36, 36)
        self.btn_stop.setStyleSheet("""
            QPushButton {
                background-color: #141c2b;
                color: #e6e6e6;
                border: 1px solid #263445;
                border-radius: 18px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #1c2a3d;
                border: 1px solid #00d4ff;
                color: #00d4ff;
            }
            QPushButton:disabled {
                background-color: #0a0f16;
                color: #4a5a6a;
                border-color: #1a1a2a;
            }
            QPushButton:pressed {
                background-color: #0f1722;
            }
        """)
        self.btn_stop.clicked.connect(self.stop)
        self.btn_stop.setEnabled(False)
        self.btn_stop.setToolTip("Stop")
        
        # Reset button
        self.btn_reset = QPushButton("⟳")
        self.btn_reset.setFixedSize(36, 36)
        self.btn_reset.setStyleSheet("""
            QPushButton {
                background-color: #141c2b;
                color: #e6e6e6;
                border: 1px solid #263445;
                border-radius: 18px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #1c2a3d;
                border: 1px solid #ffa726;
                color: #ffa726;
            }
            QPushButton:disabled {
                background-color: #0a0f16;
                color: #4a5a6a;
                border-color: #1a1a2a;
            }
            QPushButton:pressed {
                background-color: #0f1722;
            }
        """)
        self.btn_reset.clicked.connect(self.reset_song)
        self.btn_reset.setEnabled(False)
        self.btn_reset.setToolTip("Reset")
        
        controls.addStretch()
        controls.addWidget(self.btn_play)
        controls.addWidget(self.btn_stop)
        controls.addWidget(self.btn_reset)
        controls.addStretch()
        layout.addLayout(controls)
        
        # ===== Slider =====
        self.position_slider = QSlider(Qt.Horizontal)
        self.position_slider.setRange(0, 100)
        self.position_slider.setValue(0)
        self.position_slider.setEnabled(False)
        self.position_slider.setFixedHeight(16)
        self.position_slider.setStyleSheet("""
            QSlider::groove:horizontal {
                height: 4px;
                background: #1a2a3a;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                background: #00d4ff;
                width: 12px;
                height: 12px;
                margin: -4px 0;
                border-radius: 6px;
            }
            QSlider::handle:horizontal:hover {
                background: #00e5ff;
            }
            QSlider::sub-page:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00d4ff, stop:1 #00e5ff);
                border-radius: 2px;
            }
        """)
        layout.addWidget(self.position_slider)
        
        # ===== Time =====
        time_layout = QHBoxLayout()
        self.time_label = QLabel("00:00")
        self.time_label.setStyleSheet("""
            color: #78909c;
            font-size: 11px;
            font-weight: 500;
            padding: 2px 0;
            background: transparent;
            border: none;
        """)
        self.time_label.setAlignment(Qt.AlignCenter)
        time_layout.addStretch()
        time_layout.addWidget(self.time_label)
        time_layout.addStretch()
        layout.addLayout(time_layout)
        
        self.setLayout(layout)
        
        # Overall style
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0f151e, stop:1 #131b26);
                border: 1px solid rgba(0, 212, 255, 0.08);
                border-radius: 10px;
            }
        """)
    
    def load_default_song(self):
        """Load default song from assets using resource_path"""
        possible_paths = [
            resource_path("assets/music/test_sound.mp3"),
            resource_path("assets/music/song.mp3"),
            resource_path("test_sound.mp3"),
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                self.current_file = path
                try:
                    pygame.mixer.music.load(path)
                    self.btn_play.setEnabled(True)
                    self.btn_reset.setEnabled(True)
                    self.position_slider.setEnabled(True)
                    self.position_slider.setValue(0)
                    self.time_label.setText("00:00")
                    self.is_playing = False
                    self.is_paused = False
                    self.btn_play.setText("▶")
                    return
                except Exception as e:
                    print(f"Error loading song: {e}")
                    pass
        
        # If no song found
        self.btn_play.setEnabled(False)
        self.btn_reset.setEnabled(False)
        self.song_label = QLabel("No song found")
    
    def play_pause(self):
        """Play or pause the music"""
        if self.current_file is None:
            return
        
        try:
            if not self.is_playing:
                # Start playback
                if self.is_paused:
                    pygame.mixer.music.unpause()
                    self.is_paused = False
                else:
                    pygame.mixer.music.play()
                    self.timer.start()
                
                self.is_playing = True
                self.btn_play.setText("⏸")
                self.btn_stop.setEnabled(True)
                
                # Change play button to red while playing
                self.btn_play.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #ff6b6b, stop:1 #ff8787);
                        color: #0b0f14;
                        border: none;
                        border-radius: 22px;
                        font-size: 18px;
                        font-weight: bold;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #ff8787, stop:1 #ff9999);
                    }
                    QPushButton:pressed {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #e55a5a, stop:1 #ff6b6b);
                    }
                """)
                
            else:
                # Pause
                pygame.mixer.music.pause()
                self.is_playing = False
                self.is_paused = True
                self.btn_play.setText("▶")
                
                # Return to blue color
                self.btn_play.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00d4ff, stop:1 #00e5ff);
                        color: #0b0f14;
                        border: none;
                        border-radius: 22px;
                        font-size: 18px;
                        font-weight: bold;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00e5ff, stop:1 #00f0ff);
                    }
                    QPushButton:pressed {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00bcd4, stop:1 #00d4ff);
                    }
                    QPushButton:disabled {
                        background: #2a3a50;
                        color: #4a5a6a;
                    }
                """)
        except Exception as e:
            print(f"Play error: {e}")
    
    def stop(self):
        """Stop playback"""
        try:
            pygame.mixer.music.stop()
            self.is_playing = False
            self.is_paused = False
            self.btn_play.setText("▶")
            self.btn_stop.setEnabled(False)
            self.timer.stop()
            self.position_slider.setValue(0)
            self.time_label.setText("00:00")
            
            # Return to blue color
            self.btn_play.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #00d4ff, stop:1 #00e5ff);
                    color: #0b0f14;
                    border: none;
                    border-radius: 22px;
                    font-size: 18px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #00e5ff, stop:1 #00f0ff);
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #00bcd4, stop:1 #00d4ff);
                }
                QPushButton:disabled {
                    background: #2a3a50;
                    color: #4a5a6a;
                }
            """)
        except:
            pass
    
    def reset_song(self):
        """Reset song to beginning"""
        try:
            if self.current_file:
                # Reload song
                pygame.mixer.music.load(self.current_file)
                self.stop()
                self.position_slider.setValue(0)
                self.time_label.setText("00:00")
                self.is_playing = False
                self.is_paused = False
                self.btn_play.setText("▶")
                self.btn_stop.setEnabled(False)
                
                # Return to blue color
                self.btn_play.setStyleSheet("""
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00d4ff, stop:1 #00e5ff);
                        color: #0b0f14;
                        border: none;
                        border-radius: 22px;
                        font-size: 18px;
                        font-weight: bold;
                    }
                    QPushButton:hover {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00e5ff, stop:1 #00f0ff);
                    }
                    QPushButton:pressed {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #00bcd4, stop:1 #00d4ff);
                    }
                    QPushButton:disabled {
                        background: #2a3a50;
                        color: #4a5a6a;
                    }
                """)
        except:
            pass
    
    def update_position(self):
        """Update playback position"""
        try:
            if pygame.mixer.music.get_busy():
                current_pos = pygame.mixer.music.get_pos() / 1000
                total_length = self.get_total_length()
                
                if total_length > 0:
                    progress = (current_pos / total_length) * 100
                    self.position_slider.setValue(int(progress))
                    
                    current_str = self.format_time(current_pos)
                    self.time_label.setText(current_str)
            else:
                if self.is_playing:
                    self.stop()
        except:
            pass
    
    def get_total_length(self):
        """Get total length of the audio file"""
        try:
            if self.current_file:
                if self.current_file.endswith('.mp3'):
                    try:
                        from mutagen.mp3 import MP3
                        audio = MP3(self.current_file)
                        return audio.info.length
                    except:
                        pass
                elif self.current_file.endswith('.wav'):
                    try:
                        from mutagen.wave import WAVE
                        audio = WAVE(self.current_file)
                        return audio.info.length
                    except:
                        pass
            
            # If we can't get length, return 180 seconds (3 minutes)
            return 180
        except:
            return 180
    
    def format_time(self, seconds):
        """Convert seconds to mm:ss format"""
        minutes = int(seconds // 60)
        seconds = int(seconds % 60)
        return f"{minutes:02d}:{seconds:02d}"
    
    def closeEvent(self, event):
        """Close player and release resources"""
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass
        event.accept()