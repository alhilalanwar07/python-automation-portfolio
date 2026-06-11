#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🕌 Islamic Content Creator - Menu Interaktif
Script untuk menjalankan Islamic Content Creator dengan mudah
"""

from islamic_content_creator import IslamicContentCreator
import os
import json

def clear_screen():
    """Membersihkan layar terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Menampilkan header aplikasi"""
    print("\n" + "="*60)
    print("🕌 ISLAMIC CONTENT CREATOR")
    print("📱 Pembuat Konten Islami Otomatis")
    print("="*60)

def print_menu():
    """Menampilkan menu pilihan"""
    print("\n📋 PILIH JENIS KONTEN:")
    print("1. 📿 Sholawat")
    print("2. 📖 Mengaji/Tilawah")
    print("3. 🤲 Doa-doa")
    print("4. 📚 Kajian Islam")
    print("5. 🕌 Ceramah")
    print("6. 🌙 Konten Ramadan")
    print("7. 🎉 Hari Besar Islam")
    print("8. 🔧 Custom (Input sendiri)")
    print("0. ❌ Keluar")
    print("-"*40)

def get_content_type(choice):
    """Mengkonversi pilihan menu ke jenis konten"""
    content_map = {
        "1": "sholawat",
        "2": "mengaji",
        "3": "doa",
        "4": "kajian",
        "5": "ceramah",
        "6": "ramadan",
        "7": "hari_besar"
    }
    return content_map.get(choice)

def show_results_preview(content_type):
    """Menampilkan preview hasil yang dihasilkan"""
    output_file = f"islamic_content_output/islamic_content_results_{content_type}.json"
    
    if os.path.exists(output_file):
        try:
            with open(output_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print(f"\n✅ HASIL UNTUK KONTEN: {content_type.upper()}")
            print("-"*50)
            
            # Tampilkan 3 judul viral pertama
            print("🎯 CONTOH JUDUL VIRAL:")
            for i, title in enumerate(data['viral_titles'][:3], 1):
                print(f"   {i}. {title}")
            
            # Tampilkan info rencana konten
            plan = data['content_plan']
            print(f"\n📅 RENCANA KONTEN:")
            print(f"   • Durasi: {plan['duration']}")
            print(f"   • Target: {plan['target_videos']} video")
            print(f"   • Jadwal: {plan['upload_schedule']}")
            
            # Tampilkan beberapa keywords
            keywords = data['seo_keywords'][:5]
            print(f"\n🔍 KEYWORDS SEO:")
            print(f"   {', '.join(keywords)}")
            
            print(f"\n💾 File lengkap tersimpan di: {output_file}")
            
        except Exception as e:
            print(f"❌ Error membaca file: {e}")
    else:
        print(f"❌ File hasil tidak ditemukan: {output_file}")

def main():
    """Fungsi utama aplikasi"""
    creator = IslamicContentCreator()
    
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("\n🎯 Pilih nomor (0-8): ").strip()
        
        if choice == "0":
            print("\n🤲 Barakallahu fiikum! Semoga bermanfaat.")
            break
        
        elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
            content_type = get_content_type(choice)
            
            print(f"\n🔄 Membuat konten untuk: {content_type.upper()}")
            print("⏳ Mohon tunggu...")
            
            try:
                # Generate semua konten
                creator.save_project_results(content_type)
                
                print("\n✅ KONTEN BERHASIL DIBUAT!")
                
                # Tampilkan preview hasil
                show_results_preview(content_type)
                
            except Exception as e:
                print(f"❌ Error: {e}")
        
        elif choice == "8":
            custom_type = input("\n📝 Masukkan jenis konten custom: ").strip().lower()
            if custom_type:
                print(f"\n🔄 Membuat konten untuk: {custom_type.upper()}")
                print("⏳ Mohon tunggu...")
                
                try:
                    creator.save_project_results(custom_type)
                    print("\n✅ KONTEN BERHASIL DIBUAT!")
                    show_results_preview(custom_type)
                except Exception as e:
                    print(f"❌ Error: {e}")
            else:
                print("❌ Jenis konten tidak boleh kosong!")
        
        else:
            print("❌ Pilihan tidak valid!")
        
        input("\n📱 Tekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🤲 Barakallahu fiikum! Program dihentikan.")
    except Exception as e:
        print(f"\n❌ Error tidak terduga: {e}")
        input("Tekan Enter untuk keluar...")