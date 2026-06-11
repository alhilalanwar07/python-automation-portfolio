from moviepy.editor import VideoFileClip
import os
import math

def segment_video(input_file, segment_duration=60, interval=2):
    """
    Memotong video setiap interval tertentu dengan durasi segmen yang ditentukan
    
    Args:
        input_file (str): Path ke file video input
        segment_duration (int): Durasi setiap segmen dalam detik (default: 60 detik = 1 menit)
        interval (int): Interval waktu antar segmen dalam detik (default: 2 detik)
    """
    try:
        print(f"Loading video: {input_file}")
        video = VideoFileClip(input_file)
        total_duration = video.duration
        
        print(f"Total video duration: {total_duration:.2f} seconds ({total_duration/60:.2f} minutes)")
        print(f"Segment duration: {segment_duration} seconds")
        print(f"Interval between segments: {interval} seconds")
        
        # Buat folder output jika belum ada
        output_folder = "video_segments"
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
            print(f"Created output folder: {output_folder}")
        
        segment_count = 0
        current_start = 0
        
        # Loop untuk memotong video setiap interval
        while current_start < total_duration:
            # Tentukan waktu akhir segmen
            current_end = min(current_start + segment_duration, total_duration)
            
            # Skip jika durasi segmen terlalu pendek (kurang dari 5 detik)
            if current_end - current_start < 5:
                print(f"Skipping segment {segment_count + 1}: too short ({current_end - current_start:.2f}s)")
                break
            
            segment_count += 1
            
            # Buat nama file output
            output_filename = f"{output_folder}/segment_{segment_count:03d}_{current_start:.0f}s-{current_end:.0f}s.mp4"
            
            print(f"Creating segment {segment_count}: {current_start:.2f}s - {current_end:.2f}s")
            
            # Potong video
            segment = video.subclip(current_start, current_end)
            
            # Export segmen
            segment.write_videofile(
                output_filename,
                fps=24,
                preset='medium',
                threads=4,
                audio_codec='aac',
                bitrate='2500k',
                verbose=False,
                logger=None
            )
            
            # Tutup segmen untuk menghemat memori
            segment.close()
            
            print(f"✓ Segment {segment_count} saved: {output_filename}")
            
            # Pindah ke posisi berikutnya (setiap 2 detik)
            current_start += interval
        
        # Tutup video utama
        video.close()
        
        print(f"\n=== SEGMENTASI SELESAI ===")
        print(f"Total segments created: {segment_count}")
        print(f"Output folder: {output_folder}")
        print(f"Each segment duration: {segment_duration} seconds")
        print(f"Interval between segments: {interval} seconds")
        
    except Exception as e:
        print(f"Error processing video: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Pastikan file video ada di direktori yang benar")
        print("2. Periksa apakah ada ruang disk yang cukup")
        print("3. Verifikasi instalasi MoviePy: pip install moviepy")

def main():
    # Konfigurasi
    input_video = "vid.mkv"  # Nama file video input
    segment_duration = 60    # Durasi setiap segmen (1 menit)
    interval = 2            # Interval antar segmen (2 detik)
    
    print("=== VIDEO SEGMENTER ===")
    print(f"Input video: {input_video}")
    print(f"Segment duration: {segment_duration} seconds (1 minute)")
    print(f"Interval: {interval} seconds")
    print("\nStarting segmentation...\n")
    
    # Jalankan segmentasi
    segment_video(input_video, segment_duration, interval)

if __name__ == "__main__":
    main()