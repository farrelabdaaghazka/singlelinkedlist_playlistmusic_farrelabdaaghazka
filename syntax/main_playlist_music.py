from DS.module.playlist_music import Song, Playlist

def main():
    pl = Playlist()

    while True:
        print("\n" + "="*40)
        print(f"{'PLAYLIST MUSIC':^40}")
        print("="*40)
        print("1. Tambah Lagu di Awal (Prepend)")
        print("2. Tambah Lagu di Akhir (Append)")
        print("3. Cari Lagu (berdasarkan ID)")
        print("4. Hapus Lagu (berdasarkan ID)")
        print("5. Tampilkan Semua Lagu")
        print("6. Hitung Total Koleksi")
        print("-" * 40)

        pilihan = input("Pilih Menu [0-7]: ")

        if pilihan == '1':
            print("\n[Tambah Lagu di Awal]")
            id_l = int(input("Masukkan ID Lagu: "))
            judul = input("Masukkan Judul   : ")
            artis = input("Masukkan Artis   : ")
            pl.Prepend(id_l, judul, artis)
            print(" Lagu berhasil ditambahkan di awal.")

        elif pilihan == '2':
            print("\n[Tambah Lagu di Akhir]")
            id_l = int(input("Masukkan ID Lagu: "))
            judul = input("Masukkan Judul   : ")
            artis = input("Masukkan Artis   : ")
            pl.Append(id_l, judul, artis)
            print(" Lagu berhasil ditambahkan di akhir.")

        elif pilihan == '3':
            print("\n[Cari Lagu]")
            target = int(input("Masukkan ID yang dicari: "))
            hasil = pl.search_by_id(target)
            print(f"Hasil: {hasil}")

        elif pilihan == '4':
            print("\n[Hapus Lagu]")
            target = int(input("Masukkan ID yang akan dihapus: "))
            pl.delete_by_id(target)
            print(f" Proses penghapusan ID {target} selesai.")

        elif pilihan == '5':
            pl.display_playlist()

        elif pilihan == '6':
            total = pl.count_songs()
            print(f"\nJumlah lagu saat ini: {total} lagu.")


        elif pilihan == '0':
            print("\nTerima kasih! Sampai jumpa di Universitas Cakrawala.")
            break

        else:
            print("\n Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()