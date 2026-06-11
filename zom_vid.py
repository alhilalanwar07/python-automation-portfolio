from moviepy.editor import VideoFileClip
from moviepy.video.fx.all import resize

# Load video and set configuration
DURATION = 10  # Duration in seconds
ZOOM_FACTOR = 1.4  # Zoom factor
FPS = 24  # Output frame rate

try:
    # Load video and get dimensions
    video = VideoFileClip("vid.mkv").subclip(0, DURATION)
    w, h = video.size

    # Smooth zoom transition function (4-second cycle: 2s normal, 2s zoom)
    def zoom_factor(t):
        period = t % 4  # 4-second cycle
        if period <= 2:  # First 2 seconds: no zoom
            return 1
        else:  # Next 2 seconds: smooth zoom transition
            progress = (period - 2) / 2  # 0 to 1
            return 1 + (ZOOM_FACTOR - 1) * progress

    # Function to apply zoom effect to each frame
    def apply_zoom(get_frame, t):
        frame = get_frame(t)
        current_zoom = zoom_factor(t)
        
        if current_zoom == 1:
            return frame
        
        # Calculate crop dimensions
        crop_w = int(w / current_zoom)
        crop_h = int(h / current_zoom)
        
        # Calculate crop position
        x1 = int((w - crop_w) / 2)
        y1 = int((h - crop_h) / 2)
        
        # Return cropped region
        return frame[y1:y1+crop_h, x1:x1+crop_w]

    # Create final video with transform
    video_final = video.fl(apply_zoom)

    # Export with optimized settings
    print("Rendering video with zoom effects...")
    video_final.write_videofile(
        "output_zoom.mp4",
        fps=FPS,
        preset='medium',
        threads=4,
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        bitrate='3000k'
    )
    print("Video processing completed successfully!")

except Exception as e:
    print(f"Error processing video: {str(e)}")

finally:
    # Clean up resources
    try:
        video.close()
    except:
        pass