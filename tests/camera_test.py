import cv2
import numpy as np
from datetime import datetime
import time


def run():
    """
    Optimized webcam test with faster startup and better performance
    """
    # Use DirectShow for faster capture on Windows
    # Try camera indices 0, 1, 2 with faster timeout
    camera_indices = [0, 1, 2]
    
    for i in camera_indices:
        # Use CAP_DSHOW for faster initialization on Windows
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        
        if cap.isOpened():
            # Set lower resolution for faster performance
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            # Get actual resolution
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            
            # Read first frame with timeout
            ret, frame = cap.read()
            
            if ret:
                # Create window with optimized flag
                window_name = f"Camera {i} Test"
                cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
                cv2.resizeWindow(window_name, 640, 480)
                
                # Show initial frame with info
                info_text = [
                    f"Camera {i} Test",
                    f"Resolution: {width}x{height}",
                    f"FPS: {fps}",
                    "Press ESC or Q to exit"
                ]
                
                y_pos = 30
                for text in info_text:
                    cv2.putText(
                        frame,
                        text,
                        (10, y_pos),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (0, 255, 0),
                        1
                    )
                    y_pos += 25
                
                cv2.imshow(window_name, frame)
                cv2.waitKey(1)  # Small delay for window to appear
                
                # Main loop with optimized settings
                start_time = time.time()
                frame_count = 0
                fps_display = 0
                
                while True:
                    ret, frame = cap.read()
                    
                    if not ret:
                        break
                    
                    # Check if window is still open
                    try:
                        if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
                            break
                    except:
                        break
                    
                    # Calculate FPS
                    frame_count += 1
                    if time.time() - start_time >= 1.0:
                        fps_display = frame_count
                        frame_count = 0
                        start_time = time.time()
                    
                    # Add minimal info overlay
                    cv2.putText(
                        frame,
                        f"{datetime.now().strftime('%H:%M:%S')} | FPS: {fps_display}",
                        (10, height - 15),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.4,
                        (255, 255, 255),
                        1
                    )
                    
                    cv2.imshow(window_name, frame)
                    
                    # Wait key with minimal delay
                    key = cv2.waitKey(1) & 0xFF
                    if key == 27 or key == ord('q') or key == ord('Q'):
                        break
                
                cap.release()
                cv2.destroyAllWindows()
                
                return f"Camera {i} OK - {width}x{height}@{fps}fps", True
            
            cap.release()
    
    return "Camera NOT FOUND - No camera detected!", False


def run_fast():
    """
    Even faster version - just checks if camera exists without showing window
    """
    for i in range(3):
        try:
            cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
            if cap.isOpened():
                ret, _ = cap.read()
                cap.release()
                if ret:
                    return f"Camera {i} OK", True
        except:
            continue
    return "Camera NOT FOUND", False


if __name__ == "__main__":
    # Run the test
    msg, status = run()
    print(f"Result: {msg}")
    print(f"Status: {'✅ PASS' if status else '❌ FAIL'}")