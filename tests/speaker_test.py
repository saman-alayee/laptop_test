import os
import subprocess
import sys

def run():
    """
    Speaker test - Opens Windows system sound settings or plays test sound
    """
    try:
        # Method 1: Open Windows Sound Control Panel (Playback tab)
        # This opens the classic sound settings directly to playback tab
        try:
            # Open sound settings to playback devices
            subprocess.Popen(['control', 'mmsys.cpl', 'sounds'])
            return "🔊 Speaker test: Sound settings opened successfully", True
        except:
            # Fallback: Try alternative method
            pass
        
        # Method 2: Open Windows Sound Settings (modern UI)
        try:
            subprocess.Popen(['start', 'ms-settings:sound'], shell=True)
            return "🔊 Speaker test: Sound settings opened", True
        except:
            pass
        
        # Method 3: Play test sound (fallback)
        # Try multiple possible paths for test sound
        possible_paths = [
            os.path.join(os.getcwd(), "apps", "test_sound.mp3"),
            os.path.join(os.getcwd(), "assets", "music", "test_sound.mp3"),
            os.path.join(os.getcwd(), "test_sound.mp3"),
            "C:\\Windows\\Media\\Windows Notify.wav",  # Built-in Windows sound
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                if path.endswith('.mp3'):
                    # Try to play with default player
                    os.startfile(path)
                    return f"🔊 Speaker test: Playing {os.path.basename(path)}", True
                elif path.endswith('.wav'):
                    # Use Windows sound player for WAV
                    try:
                        import winsound
                        winsound.PlaySound(path, winsound.SND_FILENAME)
                        return f"🔊 Speaker test: Playing Windows test sound", True
                    except:
                        os.startfile(path)
                        return f"🔊 Speaker test: Playing {os.path.basename(path)}", True
        
        # Method 4: Simple beep (last resort)
        try:
            import winsound
            winsound.Beep(440, 1000)  # 440Hz for 1 second
            return "🔊 Speaker test: Beep test completed", True
        except:
            pass
        
        return "❌ Speaker test: Unable to test speakers", False

    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= ALTERNATIVE: OPEN PLAYBACK TAB DIRECTLY =================
def run_playback_tab():
    """
    Opens Windows Sound Control Panel directly to Playback tab
    """
    try:
        # Open sound control panel (playback devices)
        subprocess.Popen(['control', 'mmsys.cpl'])
        return "🔊 Speaker test: Sound settings opened", True
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= ALTERNATIVE: OPEN MODERN SOUND SETTINGS =================
def run_modern_sound_settings():
    """
    Opens Windows 10/11 modern sound settings
    """
    try:
        subprocess.Popen(['start', 'ms-settings:sound'], shell=True)
        return "🔊 Speaker test: Sound settings opened", True
    except Exception as e:
        return f"❌ Error: {str(e)}", False


# ================= PLAY SYSTEM TEST SOUND =================
def play_system_sound():
    """
    Plays a Windows system test sound
    """
    try:
        # Play default Windows notification sound
        import winsound
        winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS)
        return "🔊 Speaker test: System sound played", True
    except Exception as e:
        return f"❌ Error: {str(e)}", False


if __name__ == "__main__":
    # Run the test
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")