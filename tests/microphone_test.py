import sounddevice as sd
import numpy as np
import time


def run():
    """
    Optimized microphone test with better error handling and timeout
    """
    try:
        # Set shorter duration for faster test (1 second instead of 2)
        duration = 1.0
        sample_rate = 16000  # Lower sample rate for faster processing
        
        # Record with timeout protection
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype='float32'
        )
        
        # Wait with timeout (max 3 seconds)
        start_time = time.time()
        timeout = 3.0
        
        while sd.get_stream().active:
            if time.time() - start_time > timeout:
                sd.stop()
                return "⏱️ Mic test timeout", False
            time.sleep(0.05)
        
        # Calculate RMS (Root Mean Square) level
        rms = np.sqrt(np.mean(recording ** 2))
        
        # Check if microphone detected sound
        if rms > 0.005:  # Lower threshold for better sensitivity
            return f"🎤 Mic OK (Level: {rms:.3f})", True
        elif rms > 0.001:
            return f"⚠️ Mic LOW INPUT (Level: {rms:.3f})", False
        else:
            return "❌ Mic NO INPUT DETECTED", False

    except sd.PortAudioError as e:
        return f"❌ Mic ERROR: No microphone found ({str(e)})", False
    except Exception as e:
        return f"❌ Mic ERROR: {str(e)}", False


# ===== FAST VERSION (NO RECORDING, JUST CHECK) =====
def run_fast():
    """
    Ultra-fast microphone check - just tests if mic exists
    """
    try:
        import sounddevice as sd
        
        # Check if any microphone is available
        devices = sd.query_devices()
        input_devices = [d for d in devices if d['max_input_channels'] > 0]
        
        if not input_devices:
            return "❌ No microphone found", False
        
        # Get default input device
        default_input = sd.default.device[0]
        if default_input is None or default_input == -1:
            return "⚠️ No default microphone set", False
        
        return f"✅ Microphone found ({len(input_devices)} devices)", True
        
    except Exception as e:
        return f"❌ Mic ERROR: {str(e)}", False


# ===== WITH DURATION CONTROL =====
def run_custom(duration=0.5):
    """
    Microphone test with custom duration
    """
    try:
        sample_rate = 16000
        
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype='float32'
        )
        
        sd.wait()
        
        rms = np.sqrt(np.mean(recording ** 2))
        
        if rms > 0.005:
            return f"🎤 Mic OK (Level: {rms:.3f})", True
        elif rms > 0.001:
            return f"⚠️ Mic LOW INPUT (Level: {rms:.3f})", False
        else:
            return "❌ Mic NO INPUT DETECTED", False

    except Exception as e:
        return f"❌ Mic ERROR: {str(e)}", False


if __name__ == "__main__":
    msg, status = run()
    print(msg)
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")