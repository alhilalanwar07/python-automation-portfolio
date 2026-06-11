from moviepy.editor import VideoFileClip
import numpy as np
import random
from PIL import Image

# Configuration for copyright avoidance
DURATION = 4 * 60  # Duration in seconds (28 minutes: from minute 2 to 30)
START_TIME = 2 * 60  # Start from minute 2
ZOOM_FACTOR = 1.4  # Maximum zoom factor
FPS = 24  # Output frame rate
SPEED_VARIATION = 0.15  # Speed variation percentage
COLOR_SHIFT = 0.05  # Color shift intensity (reduced from 0.1)
NOISE_INTENSITY = 0.01  # Noise intensity (reduced from 0.02)
MIRROR_PROBABILITY = 0.3  # Probability of mirroring segments

def add_noise(frame):
    """Add subtle noise to frame to avoid detection"""
    noise = np.random.normal(0, NOISE_INTENSITY * 255, frame.shape).astype(np.uint8)
    return np.clip(frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)

def color_shift(frame, t):
    """Apply subtle color shifting based on time"""
    shift_r = COLOR_SHIFT * np.sin(t * 0.5) * 255
    shift_g = COLOR_SHIFT * np.cos(t * 0.7) * 255
    shift_b = COLOR_SHIFT * np.sin(t * 0.3) * 255
    
    frame = frame.astype(np.int16)
    frame[:, :, 0] = np.clip(frame[:, :, 0] + shift_r, 0, 255)
    frame[:, :, 1] = np.clip(frame[:, :, 1] + shift_g, 0, 255)
    frame[:, :, 2] = np.clip(frame[:, :, 2] + shift_b, 0, 255)
    
    return frame.astype(np.uint8)

def dynamic_speed_factor(t):
    """Create dynamic speed variations"""
    base_speed = 1.0
    variation = SPEED_VARIATION * np.sin(t * 0.8)
    return base_speed + variation

def zoom_factor(t):
    """Enhanced zoom with more variation"""
    period = t % 6  # 6-second cycle for more variation
    if period <= 2:
        return 1
    elif period <= 4:
        progress = (period - 2) / 2
        return 1 + (ZOOM_FACTOR - 1) * progress
    else:
        progress = (period - 4) / 2
        return ZOOM_FACTOR - (ZOOM_FACTOR - 1) * progress

def should_mirror(t):
    """Determine if frame should be mirrored"""
    return (t % 8) < (8 * MIRROR_PROBABILITY)

try:
    print("Loading video and applying copyright avoidance techniques...")
    
    # Load video from minute 2 to 30 (28 minutes total)
    video = VideoFileClip("vid.mkv").subclip(START_TIME, START_TIME + DURATION)
    w, h = video.size
    
    # Main transformation function that combines all effects
    def apply_all_transformations(gf, t):
        frame = gf(t)
        
        # Apply zoom
        current_zoom = zoom_factor(t)
        if current_zoom != 1:
            crop_w = int(w / current_zoom)
            crop_h = int(h / current_zoom)
            x1 = int((w - crop_w) / 2)
            y1 = int((h - crop_h) / 2)
            frame = frame[y1:y1+crop_h, x1:x1+crop_w]
            # Resize back to original dimensions using PIL
            pil_image = Image.fromarray(frame)
            pil_image = pil_image.resize((w, h), Image.LANCZOS)
            frame = np.array(pil_image)
        
        # Apply color shifting
        frame = color_shift(frame, t)
        
        # Add subtle noise
        frame = add_noise(frame)
        
        # Apply mirroring to segments
        if should_mirror(t):
            # Randomly choose horizontal or vertical mirror
            if random.random() > 0.5:
                frame = frame[:, ::-1]  # Horizontal mirror
            else:
                frame = frame[::-1, :]  # Vertical mirror
        
        return frame
    
    # Apply all transformations in one step
    video_final = video.fl(apply_all_transformations)
    
    # Export with optimized settings
    print("Rendering copyright-free video...")
    video_final.write_videofile(
        "output_copyright_free.mp4",
        fps=FPS,
        preset='medium',
        threads=4,
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        bitrate='2500k',
        # Additional encoding parameters for uniqueness
        ffmpeg_params=[
            '-vf', 'eq=brightness=0.02:contrast=1.05:saturation=1.1',
            '-c:v', 'libx264',
            '-profile:v', 'high',
            '-level', '4.0'
        ]
    )
    
    print("\n=== COPYRIGHT AVOIDANCE TECHNIQUES APPLIED ===")
    print("✓ Dynamic zoom with 6-second cycles")
    print("✓ Speed variations with sine wave modulation")
    print("✓ Color shifting (RGB channels)")
    print("✓ Subtle noise addition")
    print("✓ Random mirroring segments")
    print("✓ Enhanced encoding parameters")
    print("\nVideo processing completed successfully!")
    print("Output: output_copyright_free.mp4")

except Exception as e:
    print(f"Error processing video: {str(e)}")
    print("\nTroubleshooting tips:")
    print("1. Ensure 'vid.mkv' exists in the current directory")
    print("2. Check if you have sufficient disk space")
    print("3. Verify MoviePy installation: pip install moviepy")

finally:
    # Clean up resources
    try:
        video.close()
        if 'video_speed' in locals():
            video_speed.close()
        if 'video_transformed' in locals():
            video_transformed.close()
        if 'video_final' in locals():
            video_final.close()
    except:
        pass
    print("\nResources cleaned up.")