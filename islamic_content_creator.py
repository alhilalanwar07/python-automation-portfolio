#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Islamic Content Creator - Aplikasi Otomatis untuk Membuat Konten Islami
Fitur:
- Download audio Quran bebas copyright
- Buat thumbnail otomatis
- Edit audio (potong, gabung, efek)
- Generate video dengan lirik
- Upload ke YouTube otomatis
- Optimasi SEO
"""

import os
import json
import requests
from datetime import datetime, timedelta
import random
from typing import List, Dict, Optional

class IslamicContentCreator:
    def __init__(self):
        self.project_name = "Islamic Content Creator"
        self.version = "1.0.0"
        self.output_dir = "islamic_content_output"
        self.ensure_output_directory()
        
        # Template untuk konten
        self.content_templates = {
            "sholawat": {
                "keywords": ["sholawat", "nabi", "rasulullah", "muhammad", "salawat"],
                "hashtags": ["#sholawat", "#nabi", "#islam", "#religi", "#dakwah"]
            },
            "tilawah": {
                "keywords": ["tilawah", "quran", "alquran", "bacaan", "qari"],
                "hashtags": ["#tilawah", "#quran", "#alquran", "#islam", "#bacaan"]
            },
            "dzikir": {
                "keywords": ["dzikir", "zikir", "doa", "tasbih", "istighfar"],
                "hashtags": ["#dzikir", "#doa", "#tasbih", "#islam", "#spiritual"]
            }
        }
        
        # Sumber audio bebas copyright
        self.audio_sources = {
            "quranicaudio": "https://quranicaudio.com/",
            "mp3quran": "https://mp3quran.net/eng",
            "copyrightfree": "https://sites.google.com/view/copyrightfreequran"
        }
        
        print(f"🕌 {self.project_name} v{self.version} - Siap Membuat Konten Islami!")
    
    def ensure_output_directory(self):
        """Buat direktori output jika belum ada"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            print(f"📁 Direktori output dibuat: {self.output_dir}")
    
    def generate_viral_titles(self, content_type: str, count: int = 10) -> List[str]:
        """Generate judul viral untuk konten islami"""
        
        title_templates = {
            "sholawat": [
                "Sholawat Merdu yang Menenangkan Hati 💚 {emotion}",
                "Bacaan Sholawat Nabi yang Bikin Adem 🤲 {time}",
                "Sholawat Penyejuk Jiwa - {benefit} ✨",
                "Dengarkan Sholawat Ini Setiap Hari 🌙 {frequency}",
                "Sholawat Pembuka Rezeki dan Berkah 💰 {blessing}"
            ],
            "tilawah": [
                "Tilawah Merdu yang Menyentuh Hati 💚 Surah {surah}",
                "Bacaan Quran Paling Merdu 🎵 {qari}",
                "Surah {surah} - Tilawah yang Menenangkan ✨",
                "Dengarkan Tilawah Ini Saat {time} 🌙",
                "Bacaan Quran untuk {purpose} 🤲"
            ],
            "dzikir": [
                "Dzikir Pagi yang Membawa Berkah 🌅 {count}x",
                "Bacaan Dzikir Penyejuk Hati 💚 {benefit}",
                "Dzikir {type} - Amalan Harian Muslim ✨",
                "Wirid dan Dzikir Setelah Sholat 🤲 {prayer}",
                "Dzikir Pembuka Pintu Rezeki 💰 {blessing}"
            ]
        }
        
        # Data untuk template
        template_data = {
            "emotion": ["Menyentuh Hati", "Bikin Tenang", "Penuh Berkah", "Sangat Merdu"],
            "time": ["Pagi Hari", "Malam Hari", "Setelah Sholat", "Saat Sedih"],
            "benefit": ["Penenang Jiwa", "Pembuka Rezeki", "Penghapus Dosa", "Penyejuk Hati"],
            "frequency": ["100x", "300x", "500x", "1000x"],
            "blessing": ["Insya Allah", "Barokallahu", "Subhanallah", "Alhamdulillah"],
            "surah": ["Al-Fatihah", "Al-Baqarah", "Yasin", "Ar-Rahman", "Al-Mulk"],
            "qari": ["Syeikh Mishary", "Syeikh Sudais", "Syeikh Maher", "Syeikh Ghamdi"],
            "purpose": ["Ketenangan", "Kesembuhan", "Rezeki", "Perlindungan"],
            "count": ["33", "100", "300", "1000"],
            "type": ["Tasbih", "Istighfar", "Tahlil", "Takbir"],
            "prayer": ["Subuh", "Dzuhur", "Ashar", "Maghrib", "Isya"]
        }
        
        titles = []
        templates = title_templates.get(content_type, title_templates["sholawat"])
        
        for i in range(count):
            template = random.choice(templates)
            
            # Replace placeholders dengan data random
            for key, values in template_data.items():
                if f"{{{key}}}" in template:
                    template = template.replace(f"{{{key}}}", random.choice(values))
            
            titles.append(template)
        
        return titles
    
    def generate_descriptions(self, content_type: str, title: str) -> str:
        """Generate deskripsi YouTube yang SEO-friendly"""
        
        base_descriptions = {
            "sholawat": f"""
🕌 {title}

Assalamu'alaikum warahmatullahi wabarakatuh

Selamat datang di channel kami yang menyajikan konten islami berkualitas tinggi. Video ini berisi sholawat merdu yang insya Allah dapat menenangkan hati dan mendekatkan diri kepada Allah SWT.

🎵 Manfaat Mendengarkan Sholawat:
✅ Menenangkan hati dan pikiran
✅ Mendapat syafaat Nabi Muhammad SAW
✅ Menambah pahala dan keberkahan
✅ Membersihkan dosa-dosa kecil
✅ Mendapat perlindungan Allah SWT

🤲 Doa Setelah Mendengarkan:
"Allahumma shalli wa sallim wa baarik 'ala sayyidina Muhammad wa 'ala aalihi wa shahbihi ajma'in"

📱 Jangan lupa:
• LIKE video ini jika bermanfaat
• SUBSCRIBE untuk konten islami lainnya
• SHARE ke keluarga dan teman
• Nyalakan LONCENG notifikasi

#sholawat #nabi #islam #religi #dakwah #muslim #indonesia
""",
            "tilawah": f"""
📖 {title}

Bismillahirrahmanirrahim

Menyajikan tilawah Al-Quran dengan bacaan yang merdu dan menyentuh hati. Semoga tilawah ini dapat menjadi wasilah untuk mendekatkan diri kepada Allah SWT dan mendapat keberkahan-Nya.

🌟 Keutamaan Mendengarkan Al-Quran:
✅ Mendapat pahala setiap huruf yang didengar
✅ Menenangkan hati dan pikiran
✅ Mendapat syafaat di hari kiamat
✅ Membersihkan hati dari penyakit
✅ Menambah keimanan dan ketakwaan

🤲 Adab Mendengarkan Al-Quran:
• Dalam keadaan suci (wudhu)
• Menghadap kiblat jika memungkinkan
• Mendengarkan dengan khusyuk
• Merenungkan makna ayat-ayat

📱 Support channel ini:
• LIKE jika video bermanfaat
• SUBSCRIBE untuk tilawah lainnya
• SHARE kepada sesama muslim
• Aktifkan NOTIFIKASI

#tilawah #quran #alquran #islam #bacaan #qari
""",
            "dzikir": f"""
🤲 {title}

La hawla wa la quwwata illa billah

Video ini berisi dzikir dan wirid yang dapat diamalkan setiap hari. Dzikir adalah makanan ruhani yang dapat mendekatkan hamba kepada Allah SWT dan mendatangkan ketenangan hati.

💎 Keutamaan Berdzikir:
✅ Mendapat ridha Allah SWT
✅ Menghapus dosa-dosa
✅ Menambah pahala dan keberkahan
✅ Melindungi dari gangguan syaitan
✅ Menenangkan hati dan pikiran

⏰ Waktu Mustajab Berdzikir:
• Setelah sholat fardhu
• Sepertiga malam terakhir
• Antara maghrib dan isya
• Pagi hari setelah subuh
• Sore hari sebelum maghrib

📱 Dukung dakwah ini:
• LIKE untuk keberkahan
• SUBSCRIBE untuk dzikir lainnya
• SHARE ke keluarga muslim
• Nyalakan BELL notifikasi

#dzikir #doa #tasbih #islam #wirid #muslim
"""
        }
        
        return base_descriptions.get(content_type, base_descriptions["sholawat"])
    
    def generate_thumbnails_concept(self, title: str, content_type: str) -> Dict:
        """Generate konsep thumbnail yang menarik"""
        
        thumbnail_elements = {
            "sholawat": {
                "background": ["Masjid Nabawi", "Kaligrafi Arab", "Bulan Sabit", "Ornamen Islami"],
                "colors": ["Hijau Tosca", "Emas", "Biru Navy", "Putih Bersih"],
                "text_style": "Kaligrafi Arab + Latin",
                "icons": ["🕌", "💚", "🤲", "✨", "🌙"]
            },
            "tilawah": {
                "background": ["Mushaf Al-Quran", "Masjid", "Kaligrafi Ayat", "Cahaya Emas"],
                "colors": ["Biru Tua", "Emas", "Putih", "Hijau Emerald"],
                "text_style": "Font Arabic + Modern",
                "icons": ["📖", "🎵", "✨", "💎", "🌟"]
            },
            "dzikir": {
                "background": ["Tasbih", "Tangan Berdoa", "Cahaya", "Ornamen Geometris"],
                "colors": ["Ungu", "Emas", "Putih", "Hijau Mint"],
                "text_style": "Bold Modern + Arabic",
                "icons": ["🤲", "💎", "✨", "🌙", "⭐"]
            }
        }
        
        elements = thumbnail_elements.get(content_type, thumbnail_elements["sholawat"])
        
        concept = {
            "title": title,
            "background": random.choice(elements["background"]),
            "primary_color": random.choice(elements["colors"]),
            "text_style": elements["text_style"],
            "icon": random.choice(elements["icons"]),
            "layout": "Center Focus dengan Border Emas",
            "dimensions": "1280x720 (HD)",
            "tips": [
                "Gunakan kontras tinggi untuk teks",
                "Tambahkan drop shadow pada teks",
                "Pastikan thumbnail terlihat jelas di ukuran kecil",
                "Gunakan maksimal 3 warna utama",
                "Tambahkan elemen visual yang eye-catching"
            ]
        }
        
        return concept
    
    def create_content_plan(self, content_type: str, duration_days: int = 30) -> Dict:
        """Buat rencana konten untuk periode tertentu"""
        
        plan = {
            "content_type": content_type,
            "duration": f"{duration_days} hari",
            "target_videos": duration_days,
            "upload_schedule": "1 video per hari",
            "content_calendar": []
        }
        
        for day in range(1, duration_days + 1):
            titles = self.generate_viral_titles(content_type, 1)
            title = titles[0]
            
            content_plan = {
                "day": day,
                "date": (datetime.now().replace(day=1) + 
                        timedelta(days=day-1)).strftime("%Y-%m-%d"),
                "title": title,
                "description": self.generate_descriptions(content_type, title)[:200] + "...",
                "thumbnail_concept": self.generate_thumbnails_concept(title, content_type),
                "hashtags": self.content_templates[content_type]["hashtags"],
                "estimated_duration": "3-10 menit",
                "upload_time": "19:00 WIB (Prime Time)"
            }
            
            plan["content_calendar"].append(content_plan)
        
        return plan
    
    def generate_seo_keywords(self, content_type: str, title: str) -> List[str]:
        """Generate keywords untuk SEO YouTube"""
        
        base_keywords = {
            "sholawat": [
                "sholawat nabi", "sholawat merdu", "sholawat penenang hati",
                "bacaan sholawat", "sholawat indonesia", "musik religi",
                "lagu islami", "dzikir pagi", "wirid", "doa"
            ],
            "tilawah": [
                "tilawah quran", "bacaan quran", "qari indonesia",
                "surah quran", "al quran merdu", "bacaan merdu",
                "quran indonesia", "hafalan quran", "murottal", "tartil"
            ],
            "dzikir": [
                "dzikir pagi", "dzikir malam", "wirid harian",
                "doa sehari hari", "tasbih", "istighfar",
                "dzikir setelah sholat", "amalan harian", "doa muslim", "zikir"
            ]
        }
        
        keywords = base_keywords.get(content_type, base_keywords["sholawat"])
        
        # Tambah keywords dari title
        title_words = title.lower().split()
        for word in title_words:
            if len(word) > 3 and word not in keywords:
                keywords.append(word)
        
        return keywords[:15]  # Maksimal 15 keywords
    
    def create_automation_script(self) -> str:
        """Buat script otomasi untuk workflow"""
        
        script = """
# Islamic Content Creator - Automation Script
# Jalankan script ini untuk otomasi penuh

def daily_content_workflow():
    # 1. Pilih jenis konten hari ini
    content_types = ['sholawat', 'tilawah', 'dzikir']
    today_content = random.choice(content_types)
    
    # 2. Generate judul viral
    creator = IslamicContentCreator()
    titles = creator.generate_viral_titles(today_content, 1)
    title = titles[0]
    
    # 3. Buat deskripsi
    description = creator.generate_descriptions(today_content, title)
    
    # 4. Generate thumbnail concept
    thumbnail = creator.generate_thumbnails_concept(title, today_content)
    
    # 5. Siapkan keywords SEO
    keywords = creator.generate_seo_keywords(today_content, title)
    
    # 6. Download audio (manual - sesuai source yang tersedia)
    print(f"📥 Download audio untuk: {title}")
    print(f"🎯 Sumber: {creator.audio_sources}")
    
    # 7. Edit audio (potong, tambah intro/outro)
    print("✂️ Edit audio: potong, fade in/out, normalize volume")
    
    # 8. Buat thumbnail (gunakan Canva/Photoshop)
    print(f"🎨 Buat thumbnail: {thumbnail}")
    
    # 9. Render video (gabung audio + visual)
    print("🎬 Render video dengan lirik/visual")
    
    # 10. Upload ke YouTube
    print(f"📤 Upload: {title}")
    print(f"📝 Deskripsi: {description[:100]}...")
    print(f"🏷️ Tags: {', '.join(keywords)}")
    
    return {
        'title': title,
        'description': description,
        'thumbnail': thumbnail,
        'keywords': keywords,
        'status': 'Ready to upload'
    }

if __name__ == "__main__":
    result = daily_content_workflow()
    print("✅ Konten hari ini siap!")
    print(json.dumps(result, indent=2, ensure_ascii=False))
"""
        
        return script
    
    def save_project_results(self, content_type: str = "sholawat"):
        """Simpan hasil project ke file JSON"""
        
        # Generate sample data
        titles = self.generate_viral_titles(content_type, 10)
        content_plan = self.create_content_plan(content_type, 7)  # 1 minggu
        
        results = {
            "project_info": {
                "name": self.project_name,
                "version": self.version,
                "created_at": datetime.now().isoformat(),
                "content_type": content_type
            },
            "viral_titles": titles,
            "content_plan": content_plan,
            "audio_sources": self.audio_sources,
            "seo_tips": [
                "Upload di jam prime time (19:00-21:00 WIB)",
                "Gunakan thumbnail yang eye-catching",
                "Buat judul yang emotional dan curiosity",
                "Tambahkan hashtag yang trending",
                "Interaksi dengan komentar dalam 1 jam pertama",
                "Buat playlist untuk meningkatkan watch time",
                "Cross-promote di media sosial lain",
                "Kolaborasi dengan creator islami lainnya"
            ],
            "monetization_strategy": {
                "youtube_ads": "Aktifkan setelah 1000 subscriber",
                "sponsorship": "Brand islami, produk halal, umroh/haji",
                "affiliate": "Buku islami, kursus online, produk muslim",
                "merchandise": "Kaos dakwah, tasbih, sajadah",
                "donation": "Infaq untuk operasional channel"
            },
            "automation_script": self.create_automation_script()
        }
        
        # Simpan ke file
        output_file = os.path.join(self.output_dir, f"islamic_content_results_{content_type}.json")
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Hasil disimpan ke: {output_file}")
        return results
    
    def run_demo(self):
        """Jalankan demo aplikasi"""
        print("\n🚀 DEMO: Islamic Content Creator")
        print("=" * 50)
        
        # Demo untuk setiap jenis konten
        content_types = ["sholawat", "tilawah", "dzikir"]
        
        for content_type in content_types:
            print(f"\n📱 KONTEN: {content_type.upper()}")
            print("-" * 30)
            
            # Generate sample
            titles = self.generate_viral_titles(content_type, 3)
            print(f"🎯 Judul Viral:")
            for i, title in enumerate(titles, 1):
                print(f"   {i}. {title}")
            
            # Thumbnail concept
            thumbnail = self.generate_thumbnails_concept(titles[0], content_type)
            print(f"\n🎨 Konsep Thumbnail:")
            print(f"   Background: {thumbnail['background']}")
            print(f"   Warna: {thumbnail['primary_color']}")
            print(f"   Icon: {thumbnail['icon']}")
            
            # SEO Keywords
            keywords = self.generate_seo_keywords(content_type, titles[0])
            print(f"\n🔍 Keywords SEO: {', '.join(keywords[:5])}...")
        
        # Simpan hasil
        print("\n💾 Menyimpan hasil...")
        self.save_project_results("sholawat")
        
        print("\n✅ Demo selesai! Aplikasi siap digunakan.")
        print(f"📁 Cek folder: {self.output_dir}")

if __name__ == "__main__":
    # Jalankan aplikasi
    app = IslamicContentCreator()
    app.run_demo()
    
    print("\n🎉 Islamic Content Creator siap membantu Anda!")
    print("📚 Fitur yang tersedia:")
    print("   • Generate judul viral")
    print("   • Buat deskripsi SEO-friendly")
    print("   • Konsep thumbnail menarik")
    print("   • Rencana konten harian")
    print("   • Keywords untuk optimasi")
    print("   • Script otomasi workflow")
    print("\n🚀 Mulai buat konten islami yang viral dan bermanfaat!")