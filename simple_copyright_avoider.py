from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
import numpy as np
import random

def simple_copyright_avoidance(input_file, output_file="simple_copyright_free.mp4"):
    """
    Teknik sederhana namun efektif untuk menghindari copyright:
    1. Flip horizontal/vertikal
    2. Perubahan kecepatan ringan
    3. Watermark transparan
    4. Crop ringan
    5. Perubahan brightness/contrast
    """
    try:
        print("Loading video...")
        video = VideoFileClip(input_file)
        
        # 1. FLIP HORIZONTAL (paling efektif dan mudah)
        print("Applying horizontal flip...")
        video_flipped = video.fx(lambda clip: clip.resize(lambda t: (-1, 1)))
        
        # 2. PERUBAHAN KECEPATAN RINGAN (1.05x lebih cepat)
        print("Applying speed change...")
        video_speed = video_flipped.fx(lambda clip: clip.speedx(1.05))
        
        # 3. CROP RINGAN (potong 2% dari setiap sisi)
        print("Applying light crop...")
        w, h = video_speed.size
        crop_margin = 0.02  # 2%
        x1 = int(w * crop_margin)
        y1 = int(h * crop_margin)
        x2 = int(w * (1 - crop_margin))
        y2 = int(h * (1 - crop_margin))
        video_cropped = video_speed.crop(x1=x1, y1=y1, x2=x2, y2=y2)
        
        # 4. WATERMARK TRANSPARAN
        print("Adding transparent watermark...")
        watermark = TextClip("Processed", fontsize=30, color='white', font='Arial')
        watermark = watermark.set_opacity(0.1).set_duration(video_cropped.duration)
        watermark = watermark.set_position(('right', 'bottom'))
        
        # Gabungkan video dengan watermark
        final_video = CompositeVideoClip([video_cropped, watermark])
        
        # 5. EXPORT DENGAN PARAMETER KHUSUS
        print("Exporting video...")
        final_video.write_videofile(
            output_file,
            fps=25,  # Ubah FPS dari aslinya
            preset='medium',
            bitrate='2000k',
            audio_codec='aac',
            # Parameter ffmpeg untuk mengubah karakteristik video
            ffmpeg_params=[
                '-vf', 'eq=brightness=0.05:contrast=1.1:saturation=0.95',  # Ubah brightness/contrast
                '-c:v', 'libx264',
                '-profile:v', 'main'  # Ubah profile encoding
            ]
        )
        
        print("\n=== TEKNIK ANTI-COPYRIGHT SEDERHANA DITERAPKAN ===")
        print("✓ Horizontal flip (paling efektif)")
        print("✓ Speed change (1.05x)")
        print("✓ Light crop (2% margin)")
        print("✓ Transparent watermark")
        print("✓ Brightness/contrast adjustment")
        print("✓ FPS change (25fps)")
        print(f"\nOutput: {output_file}")
        
        # Cleanup
        video.close()
        video_flipped.close()
        video_speed.close()
        video_cropped.close()
        final_video.close()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        print("\nTips:")
        print("1. Pastikan file video ada")
        print("2. Cek instalasi MoviePy")
        print("3. Pastikan ada ruang disk cukup")

def ultra_simple_method(input_file, output_file="ultra_simple.mp4"):
    """
    Metode PALING SEDERHANA - hanya flip horizontal + speed change
    Efektivitas tinggi dengan usaha minimal
    """
    try:
        print("Ultra simple method - Loading video...")
        video = VideoFileClip(input_file)
        
        # Hanya 2 langkah:
        # 1. Flip horizontal
        video_flipped = video.fx(lambda clip: clip.resize(lambda t: (-1, 1)))
        
        # 2. Ubah kecepatan sedikit
        video_final = video_flipped.fx(lambda clip: clip.speedx(1.08))
        
        # Export
        video_final.write_videofile(
            output_file,
            fps=24,
            preset='fast',
            bitrate='2500k'
        )
        
        print("\n=== ULTRA SIMPLE METHOD SELESAI ===")
        print("✓ Horizontal flip")
        print("✓ Speed change (1.08x)")
        print(f"Output: {output_file}")
        
        # Cleanup
        video.close()
        video_flipped.close()
        video_final.close()
        
    except Exception as e:
        print(f"Error: {str(e)}")

def main():
    input_video = "vid_2.mp4"
    
    print("=== PILIHAN METODE ANTI-COPYRIGHT ===")
    print("1. Simple method (6 teknik)")
    print("2. Ultra simple method (2 teknik saja)")
    
    choice = input("Pilih metode (1/2): ").strip()
    
    if choice == "1":
        simple_copyright_avoidance(input_video)
    elif choice == "2":
        ultra_simple_method(input_video)
    else:
        print("Menjalankan ultra simple method (default)...")
        ultra_simple_method(input_video)

if __name__ == "__main__":
    main()