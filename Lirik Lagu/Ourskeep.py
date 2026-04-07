import sys
import time

def jalanin_lirik():
    # 1. Definisi lirik ada di dalam fungsi, di sini ia aman dikenal.
    lirik = [
        ("Do you ever feel the need to", 0.07), # Diubah menjadi delay cepat untuk efek mengetik
        ("get away from me?", 0.07),
        ("Do I bore you?", 0.05),
        ("Or do you want to", 0.07),
        ("Take me from this crowded place to", 0.05),
        ("Somewhere we can find some peace?", 0.05),
        ("And the world is ours", 0.05),
        ("to keep...", 0.05),
    ]

    # Catatan: Saya mengubah delay_karakter menjadi 0.05 agar efek mengetik (typing effect)
    # terlihat lebih baik. Delay yang terlalu besar (seperti 1.5) akan membuat satu huruf
    # butuh waktu 1.5 detik.

    print("\n=== Ours to Keep ===\n")
    time.sleep(1) # Jeda awal

    # 2. Perulangan (loop) juga ada di dalam fungsi, jadi ia bisa mengakses 'lirik'.
    for baris_lagu, delay_karakter in lirik:
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush() # Memastikan teks langsung muncul di layar
            time.sleep(delay_karakter) # Jeda untuk setiap karakter

        # Setelah satu baris selesai, beri jeda sebelum baris berikutnya
        time.sleep(1.5) 
        print('') 

# Panggil fungsi untuk menjalankannya
jalanin_lirik()