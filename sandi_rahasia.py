"""
Sandi Rahasia (versi Python)
Mengenkripsi dan mendekripsi teks atau ucapan dengan sandi Caesar, Vigenère, dan Affine.

Cara pakai:
    python sandi_rahasia.py          -> menjalankan program
    python sandi_rahasia.py --uji    -> menjalankan uji otomatis (tanpa mikrofon)

Untuk fitur mikrofon, pasang dulu library berikut:
    pip install SpeechRecognition pyaudio
Pengenalan suara memakai layanan Google, jadi butuh koneksi internet.
"""
import sys


# ---------- Bagian matematika (teori bilangan) ----------

def invers(a):
    """Cari invers a modulo 26, yaitu bilangan i sehingga (a * i) mod 26 = 1.
    Hasilnya None jika a tidak relatif prima dengan 26."""
    for i in range(1, 26):
        if (a * i) % 26 == 1:
            return i
    return None


def proses(teks, mode, sandi, k=0, kata="", a=1, b=0):
    """Enkripsi (mode='enc') atau dekripsi (mode='dec') sebuah teks.
    Mengembalikan (hasil, daftar_langkah). Karakter non-huruf dibiarkan apa adanya."""
    enc = mode == "enc"

    ai = None
    if sandi == "affine":
        ai = invers(a % 26)
        if ai is None:
            raise ValueError("Nilai a harus relatif prima dengan 26 "
                             "(misalnya 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25).")

    if sandi == "vigenere":
        kata = "".join(c for c in kata if c.isascii() and c.isalpha()).upper()
        if not kata:
            raise ValueError("Kata kunci harus berisi huruf.")

    hasil, langkah, j = [], [], 0
    for ch in teks:
        if not (ch.isascii() and ch.isalpha()):
            hasil.append(ch)
            continue

        dasar = 65 if ch.isupper() else 97   # 65 = 'A', 97 = 'a'
        x = ord(ch) - dasar                  # huruf jadi angka 0..25

        if sandi == "affine":
            if enc:
                y = (a * x + b) % 26
                rumus = f"({a}·{x} + {b}) mod 26"
            else:
                y = (ai * (x - b)) % 26
                rumus = f"{ai}·({x} − {b}) mod 26"
        else:
            geser = k
            if sandi == "vigenere":
                geser = ord(kata[j % len(kata)]) - 65   # geser mengikuti huruf kunci
                j += 1
            y = (x + geser) % 26 if enc else (x - geser) % 26
            rumus = f"({x} {'+' if enc else '−'} {geser}) mod 26"

        hasil.append(chr(dasar + y))
        langkah.append(f"{ch.upper()} → {x} → {rumus} = {y} → {chr(65 + y)}")

    return "".join(hasil), langkah


# ---------- Bagian mikrofon ----------

def dengar_mikrofon():
    """Merekam ucapan lalu mengubahnya jadi teks (bahasa Indonesia). Mengembalikan None jika gagal."""
    try:
        import speech_recognition as sr
    except ImportError:
        print("Library belum terpasang. Jalankan: pip install SpeechRecognition pyaudio")
        return None

    pengenal = sr.Recognizer()
    try:
        with sr.Microphone() as sumber:
            print("Mendengarkan… silakan bicara.")
            pengenal.adjust_for_ambient_noise(sumber, duration=0.5)
            audio = pengenal.listen(sumber, timeout=8, phrase_time_limit=15)
        return pengenal.recognize_google(audio, language="id-ID")
    except sr.WaitTimeoutError:
        print("Tidak ada suara terdeteksi. Coba lagi.")
    except sr.UnknownValueError:
        print("Ucapan tidak bisa dikenali. Coba bicara lebih jelas.")
    except sr.RequestError:
        print("Pengenalan suara butuh koneksi internet.")
    except (OSError, AttributeError):
        print("Mikrofon tidak ditemukan atau PyAudio belum terpasang.")
    return None


# ---------- Bagian tampilan di terminal ----------

def minta_angka(pesan, bawaan):
    while True:
        isi = input(f"{pesan} [{bawaan}]: ").strip()
        if isi == "":
            return bawaan
        try:
            return int(isi)
        except ValueError:
            print("Masukkan angka bulat.")


def pilih_sandi():
    print("\nPilih sandi:\n  1. Caesar\n  2. Vigenère\n  3. Affine")
    pilihan = input("Pilihan [1]: ").strip() or "1"
    if pilihan == "2":
        kata = input("Kata kunci [KUNCI]: ").strip() or "KUNCI"
        return "vigenere", {"kata": kata}
    if pilihan == "3":
        a = minta_angka("Nilai a", 5)
        b = minta_angka("Nilai b", 8)
        return "affine", {"a": a, "b": b}
    return "caesar", {"k": minta_angka("Geser k", 3)}


def tampilkan_langkah(langkah, batas=12):
    print("\nLangkah per huruf:")
    for baris in langkah[:batas]:
        print("  ", baris)
    if len(langkah) > batas:
        print(f"   …dan {len(langkah) - batas} huruf lainnya dengan cara yang sama.")


def enkripsi_dan_tawarkan_kembali(teks, sandi, kunci):
    try:
        hasil, langkah = proses(teks, "enc", sandi, **kunci)
    except ValueError as e:
        print("Gagal:", e)
        return
    print(f"\nHasil enkripsi: {hasil}")
    tampilkan_langkah(langkah)
    if input("\nKembalikan ke normal? (y/n) [y]: ").strip().lower() in ("", "y"):
        asli, _ = proses(hasil, "dec", sandi, **kunci)
        print(f"Teks asli kembali: {asli}")


def main():
    print("=== Sandi Rahasia ===")
    sandi, kunci = pilih_sandi()
    while True:
        print("\nMenu:\n  1. Ketik teks lalu enkripsi\n  2. Bicara lewat mikrofon lalu enkripsi"
              "\n  3. Dekripsi teks sandi\n  4. Ganti sandi atau kunci\n  0. Keluar")
        pilihan = input("Pilihan: ").strip()
        if pilihan == "1":
            enkripsi_dan_tawarkan_kembali(input("Ucapanmu: "), sandi, kunci)
        elif pilihan == "2":
            teks = dengar_mikrofon()
            if teks:
                print(f"Terdengar: {teks}")
                enkripsi_dan_tawarkan_kembali(teks, sandi, kunci)
        elif pilihan == "3":
            try:
                hasil, langkah = proses(input("Teks sandi: "), "dec", sandi, **kunci)
                print(f"\nTeks asli: {hasil}")
                tampilkan_langkah(langkah)
            except ValueError as e:
                print("Gagal:", e)
        elif pilihan == "4":
            sandi, kunci = pilih_sandi()
        elif pilihan == "0":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak dikenal.")


# ---------- Uji otomatis ----------

def uji():
    contoh = "Halo, apa kabar? Dijkstra H ke D = 19."
    kasus = [("caesar", {"k": 3}), ("vigenere", {"kata": "KUNCI"}), ("affine", {"a": 5, "b": 8})]
    for sandi, kunci in kasus:
        sandi_teks, _ = proses(contoh, "enc", sandi, **kunci)
        kembali, _ = proses(sandi_teks, "dec", sandi, **kunci)
        status = "LULUS" if kembali == contoh else "GAGAL"
        print(f"[{status}] {sandi:9} -> {sandi_teks}")
    try:
        proses("tes", "enc", "affine", a=13, b=0)
        print("[GAGAL] a = 13 seharusnya ditolak")
    except ValueError:
        print("[LULUS] a = 13 ditolak (tidak relatif prima dengan 26)")


if __name__ == "__main__":
    if "--uji" in sys.argv:
        uji()
    else:
        main()
