import os
from PIL import Image, ImageEnhance

def proses_foto_profil(nama_file_asal="gesta.jpg", nama_file_hasil="gesta.jpg", ukuran=600):
    # Cek apakah file foto ada di folder saat ini
    if not os.path.exists(nama_file_asal):
        print(f"[ERROR] File '{nama_file_asal}' tidak ditemukan di folder ini.")
        print("Pastikan file foto sudah ada di folder: C:\\Users\\Hype AMD\\Documents\\CV Gesta\\")
        return

    # Buka gambar dan konversi ke format RGB standar
    img = Image.open(nama_file_asal).convert("RGB")

    # Potong bagian tengah menjadi persegi (1:1) agar pas di bingkai lingkaran
    lebar, tinggi = img.size
    sisi = min(lebar, tinggi)
    kiri = (lebar - sisi) // 2
    atas = (tinggi - sisi) // 2
    img_kotak = img.crop((kiri, atas, kiri + sisi, atas + sisi))

    # Ubah resolusi menjadi 600x600 piksel agar tajam namun tetap ringan dimuat
    img_resized = img_kotak.resize((ukuran, ukuran), Image.Resampling.LANCZOS)

    # Sedikit penyesuaian ketajaman dan kontras agar menyatu dengan tema gelap
    img_sharp = ImageEnhance.Sharpness(img_resized).enhance(1.15)
    img_final = ImageEnhance.Contrast(img_sharp).enhance(1.05)

    # Simpan hasil akhir
    img_final.save(nama_file_hasil, "JPEG", quality=92)
    print(f"[SUKSES] Foto berhasil diproses dan disimpan sebagai '{nama_file_hasil}' ({ukuran}x{ukuran} px).")

if __name__ == "__main__":
    # Ganti 'foto_mentah.png' jika nama file foto asli Anda berbeda
    file_sumber = "gesta.jpg"
    proses_foto_profil(nama_file_asal=file_sumber, nama_file_hasil="gesta.jpg")