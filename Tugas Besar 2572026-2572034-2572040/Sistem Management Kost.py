### Tugas Besar Dasar Pemrograman ###
## Sistem Manajemen Kamar Kos ##
# Author : 2572026-Revel Joshua || 2572034-Reginald Cristoval Surya Pratama || 2572040-Varrel Imannuel Sinaij

## Fungsi untuk deklarasi ketersediaan kamar
# db_kamar : array data kamar (array of string)
# idx : indeks untuk pesanan kamar ke-n / indeks untuk db_kamar (integer)
# no_kamar : inisialisasi nomor kamar (string)
# fungsi mengirimkan nilai db_kamar
def inisialisasi_database():
    db_kamar = [None] * 20 
    idx = 0
    
    for i in range(1, 11):
        if (i < 10):
            no_kamar = "10" + str(i)
        else:
            no_kamar = "1" + str(i)
        db_kamar[idx] = [no_kamar, "Reguler", "Tersedia", "-", "-", "-", "-", "-", "-", "-", 0, 0, 0]
        idx += 1
        
    for i in range(1, 11):
        if (i < 10):
            no_kamar = "20" + str(i)
        else:
            no_kamar = "2" + str(i)
        db_kamar[idx] = [no_kamar, "VVIP", "Tersedia", "-", "-", "-", "-", "-", "-", "-", 0, 0, 0]
        idx += 1
        
    return db_kamar

## Fungsi untuk menampilkan denah dan ketersediaan kamar
# idx : indeks untuk array kamar (integer)
# baris_str : string kosong untuk menyimpan data kamar dan di print (string)
# kamar : variabel untuk menampung data satu kamar tertentu (array of string)
# status_simbol : variabel penampung simbol ketersediaan [ ] atau [X] (string)
def tampilkan_denah(db_kamar):
    print("\n" + "="*50)
    print("=== DENAH & KETERSEDIAAN KAMAR ===")
    print("="*50)
    
    print("\nLantai 2 (VVIP - Kamar Mandi Dalam - Rp3.000.000):")
    idx = 10 
    for i in range(2): 
        baris_str = ""
        for j in range(5): 
            kamar = db_kamar[idx]
            if (kamar[2] == "Terisi"):
                status_simbol = "[X]"
            else:
                status_simbol = "[ ]"
            baris_str += kamar[0] + status_simbol + "  "
            idx += 1
        print(baris_str)
        
    print("\nLantai 1 (Reguler - Kamar Mandi Luar - Rp1.500.000):")
    idx = 0 
    for i in range(2):
        baris_str = ""
        for j in range(5):
            kamar = db_kamar[idx]
            if (kamar[2] == "Terisi"):
                status_simbol = "[X]"
            else:
                status_simbol = "[ ]"
            baris_str += kamar[0] + status_simbol + "  "
            idx += 1
        print(baris_str)
        
    print("\nKeterangan: [ ] = Tersedia | [X] = Terisi")

## Fungsi untuk memecah tanggal hari, bulan dan tahun
# hari_str : variabel untuk menampung hari (string)
# bulan_str : variabel untuk menampung bulan (string)
# tahun_str : variabel untuk menampung tahun (string)
# fungsi mengirimkan nilai integer dari hari, bulan dan tahun
def pecah_tanggal(tgl_str):
    hari_str = tgl_str[0] + tgl_str[1]
    bulan_str = tgl_str[3] + tgl_str[4]
    tahun_str = tgl_str[6] + tgl_str[7] + tgl_str[8] + tgl_str[9]
    
    return int(hari_str), int(bulan_str), int(tahun_str)

## Fungsi untuk cek validasi tanggal (tanggal 30 dan 31, bulan februari kabisat atau bukan)
# tgl_str : parameter string tanggal yang divalidasi (string)
# hari, bulan, tahun : var. menampung hasil parsing fungsi pecah_tanggal (integer)
# hari_maksimal : array batas jumlah hari maksimal tiap bulan (array of integer)
# is_kabisat : var. penanda status tahun kabisat (boolean)
# fungsi mengirimkan nilai boolean (True jika valid, False jika salah)
def cek_tanggal_valid(tgl_str):
    if (len(tgl_str) != 10):
        return False
        
    if (tgl_str[2] != "-") or (tgl_str[5] != "-"):
        return False
        
    if (tgl_str[0] < '0') or (tgl_str[0] > '9'): return False
    if (tgl_str[1] < '0') or (tgl_str[1] > '9'): return False
    
    if (tgl_str[3] < '0') or (tgl_str[3] > '9'): return False
    if (tgl_str[4] < '0') or (tgl_str[4] > '9'): return False
    
    if (tgl_str[6] < '0') or (tgl_str[6] > '9'): return False
    if (tgl_str[7] < '0') or (tgl_str[7] > '9'): return False
    if (tgl_str[8] < '0') or (tgl_str[8] > '9'): return False
    if (tgl_str[9] < '0') or (tgl_str[9] > '9'): return False
    
    hari, bulan, tahun = pecah_tanggal(tgl_str)
    
    if (bulan < 1) or (bulan > 12):
        return False
        
    hari_maksimal = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    is_kabisat = False
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        is_kabisat = True
        
    if is_kabisat:
        hari_maksimal[2] = 29
        
    if (hari < 1) or (hari > hari_maksimal[bulan]):
        return False
        
    return True

## Fungsi untuk hitung tanggal berakhirnya sewa / durasi sewa
# tgl_mulai_str : parameter string tanggal awal masuk sewa (string)
# durasi_bulan : parameter jumlah bulan masa sewa (integer)
# hari, bulan, tahun : var. hasil pecahan komponen tanggal awal (integer)
# hari_maksimal : array batas jumlah hari maksimal tiap bulan (array of integer)
# is_kabisat : var. penanda status tahun kabisat (boolean)
# hari_str : var. penampung komponen hari yang sudah diformat ke string (string)
# bulan_str : var. penampung komponen bulan yang sudah diformat ke string (string)
# tahun_str : var. penampung komponen tahun yang sudah diformat ke string (string)
# fungsi mengirimkan nilai string gabungan tanggal selesai (DD-MM-YYYY)
def hitung_tanggal_selesai(tgl_mulai_str, durasi_bulan):
    hari, bulan, tahun = pecah_tanggal(tgl_mulai_str)
    bulan += durasi_bulan
    
    while (bulan > 12):
        bulan -= 12
        tahun += 1
        
    hari_maksimal = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    is_kabisat = False
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        is_kabisat = True
        
    if is_kabisat:
        hari_maksimal[2] = 29
        
    if (hari > hari_maksimal[bulan]):
        hari = hari_maksimal[bulan]
        
    if (hari > 9):
        hari_str = str(hari)
    else:
        hari_str = "0" + str(hari)
        
    if (bulan > 9):
        bulan_str = str(bulan)
    else:
        bulan_str = "0" + str(bulan)
        
    tahun_str = str(tahun)
    
    return hari_str + "-" + bulan_str + "-" + tahun_str

## Fungsi untuk memproses pendaftaran penghuni baru, kalkulasi harga, diskon, dan input ke database
# db_kamar : parameter basis data kamar saat ini (array of string)
# kategori_kamar : array master tipe kamar yang tersedia (array of string)
# harga_per_bulan : array master harga dasar sewa berdasarkan tipe (array of integer)
# no_kamar : var. input nomor kamar tujuan dari user (string)
# indeks_kamar : var. penunjuk posisi indeks kamar di database, -1 jika tidak ketemu (integer)
# i : var. counter pengendali while pencarian (integer)
# ketemu : var. flag status pencarian kamar (boolean)
# nama : var. input nama penyewa (string)
# tgl_mulai : var. input tanggal mulai sewa (string)
# pilihan_durasi : var. input pilihan menu paket durasi (string)
# durasi_bulan : var. jumlah konversi bulan sewa (integer)
# teks_periode : var. deskripsi jenis periode sewa (string)
# diskon_persen : var. besaran persentase diskon yang didapat (float)
# tgl_selesai : var. hasil proyeksi tanggal masa sewa berakhir (string)
# status_bayar : var. input status pelunasan (string)
# metode_bayar : var. input metode pembayaran (string)
# tipe_kamar : var. menampung tipe kamar yang dipilih (string)
# idx_harga : var. indeks penunjuk harga pada array harga_per_bulan (integer)
# harga_dasar : var. tarif bulanan kamar pilihan (integer)
# tagihan_awal : var. total harga sebelum diskon (float/integer)
# nilai_diskon : var. nominal potongan harga yang didapat (float)
# total_bayar : var. total akhir biaya sewa bersih (float)
# info_diskon : var. teks label diskon untuk disimpan (string)
# fungsi mengirimkan nilai db_kamar terbaru
def sewa_kamar(db_kamar):
    kategori_kamar = ["Reguler", "VVIP"]
    harga_per_bulan = [1500000, 3000000]
    
    tampilkan_denah(db_kamar)
    no_kamar = input("\nMasukkan Nomor Kamar yang ingin disewa: ")
    
    indeks_kamar = -1
    i = 0
    ketemu = False
    
    while (i < 20) and (ketemu == False):
        if (db_kamar[i][0] == no_kamar):
            indeks_kamar = i
            ketemu = True  
        
        i += 1 
            
    if (indeks_kamar == -1):
        print("Nomor kamar tidak ditemukan!")
        return db_kamar
    elif (db_kamar[indeks_kamar][2] == "Terisi"):
        print("Kamar sudah terisi! Silakan pilih kamar lain.")
        return db_kamar
        
    nama = input("Masukkan Nama Penyewa: ")
    print("WARNING: Wajib gunakan format DD-MM-YYYY secara pas! (Misal: 05-08-2024)")
    tgl_mulai = input("Tanggal Mulai Sewa: ")
    
    if not cek_tanggal_valid(tgl_mulai):
        print("="*50)
        print("ERROR: Tanggal tidak valid atau format salah!")
        print("Silakan ulangi proses penyewaan dari awal.")
        print("="*50)
        return db_kamar
        
    print("\nPilih Durasi Sewa:")
    print("1. 1 Bulan")
    print("2. 6 Bulan (Diskon 5%)")
    print("3. 1 Tahun (Diskon 12%)")
    pilihan_durasi = input("Pilihan (1/2/3): ")
    
    durasi_bulan = 1
    teks_periode = "Bulanan"
    diskon_persen = 0.0
    if (pilihan_durasi == "2"):
        durasi_bulan = 6
        diskon_persen = 0.05
    elif (pilihan_durasi == "3"):
        durasi_bulan = 12
        teks_periode = "Tahunan"
        diskon_persen = 0.12
        
    tgl_selesai = hitung_tanggal_selesai(tgl_mulai, durasi_bulan)
        
    status_bayar = input("Status Bayar (Cicil / Lunas): ")
    metode_bayar = input("Metode Bayar (Tunai / Non Tunai): ")
    
    tipe_kamar = db_kamar[indeks_kamar][1]
    if (tipe_kamar == "Reguler"):
        idx_harga = 0
    else:
        idx_harga = 1
    harga_dasar = harga_per_bulan[idx_harga]
    
    tagihan_awal = harga_dasar * durasi_bulan
    nilai_diskon = tagihan_awal * diskon_persen
    total_bayar = tagihan_awal - nilai_diskon
    
    info_diskon = "-"
    if (diskon_persen > 0):
        info_diskon = "Diskon " + str(int(diskon_persen*100)) + "%"
    
    db_kamar[indeks_kamar] = [
        no_kamar, tipe_kamar, "Terisi", nama, tgl_mulai, tgl_selesai, 
        status_bayar, teks_periode, metode_bayar, info_diskon, total_bayar, 0, tagihan_awal
    ]
    
    print("\n--- SEWA BERHASIL ---")
    print("Nama: " + nama + " | Status: " + status_bayar + " | Metode: " + metode_bayar)
    print("Periode: " + tgl_mulai + " s/d " + tgl_selesai)
    print("Total Bayar: Rp" + str(int(total_bayar)) + " (" + info_diskon + ")")
    
    return db_kamar

## Fungsi untuk memberikan denda 2% kepada penyewa yang terlambat membayar (selain status Lunas)
# db_kamar : parameter basis data kamar saat ini (array)
# no_kamar : var. input nomor kamar yang dicari (string)
# i : var. counter looping penelusuran data kamar (integer)
# status_bayar : var. menyimpan status pembayaran kamar saat ini (string)
# tagihan_awal : var. mengambil data komponen tagihan awal tanpa diskon (float/integer)
# denda : var. hitungan denda sebesar 2% dari tagihan awal (float)
# fungsi mengirimkan nilai db_kamar terbaru
def catat_denda_keterlambatan(db_kamar):
    no_kamar = input("Masukkan Nomor Kamar penyewa yang telat bayar: ")
    
    for i in range(20):
        if (db_kamar[i][0] == no_kamar) and (db_kamar[i][2] == "Terisi"):
            status_bayar = db_kamar[i][6]
            if (status_bayar == "Lunas") or (status_bayar == "lunas") or (status_bayar == "LUNAS"):
                print("="*50)
                print("INFO: Penyewa kamar " + no_kamar + " sudah LUNAS.")
                print("Tidak bisa dikenakan denda keterlambatan!")
                print("="*50)
                return db_kamar
                
            tagihan_awal = db_kamar[i][12]
            denda = tagihan_awal * 0.02 
            
            db_kamar[i][10] += denda 
            db_kamar[i][9] = "Kena Denda 2%" 
            
            print("\nDenda 2% (Rp" + str(int(denda)) + ") berhasil ditambahkan!")
            print("Total Tagihan terbaru untuk kamar " + no_kamar + " menjadi Rp" + str(int(db_kamar[i][10])))
            return db_kamar
            
    print("Kamar tidak ditemukan atau sedang kosong.")
    return db_kamar

## Fungsi untuk mengosongkan kembali data kamar yang masa sewanya habis / keluar
# db_kamar : parameter basis data kamar saat ini (array)
# no_kamar : var. input nomor kamar yang akan checkout (string)
# i : var. counter looping penelusuran data kamar (integer)
# nama_penghuni : var. menampung nama penghuni sebelum datanya direset (string)
# tipe_kamar : var. menampung tipe kamar (string)
# fungsi mengirimkan nilai db_kamar terbaru
def checkout_kamar(db_kamar):
    no_kamar = input("Masukkan Nomor Kamar yang akan habis masa sewa/keluar: ")
    
    for i in range(20):
        if (db_kamar[i][0] == no_kamar):
            if (db_kamar[i][2] == "Tersedia"):
                print("Kamar " + no_kamar + " memang sudah dalam keadaan kosong.")
                return db_kamar
                
            nama_penghuni = db_kamar[i][3]
            tipe_kamar = db_kamar[i][1]
            
            db_kamar[i] = [no_kamar, tipe_kamar, "Tersedia", "-", "-", "-", "-", "-", "-", "-", 0, 0, 0]
            
            print("\n" + "="*50)
            print("CHECKOUT BERHASIL")
            print("="*50)
            print("Penghuni atas nama " + nama_penghuni + " telah keluar.")
            print("Kamar " + no_kamar + " kini berstatus Tersedia.")
            return db_kamar
            
    print("Nomor kamar tidak valid.")
    return db_kamar

## Fungsi mendata keluhan penghuni serta memberikan peringatan jika akumulasi denda melebihi batas
# db_kamar : parameter basis data kamar saat ini (array)
# no_kamar : var. input nomor kamar yang ingin mengajukan komplain (string)
# i : var. counter pengendali loop while (integer)
# ketemu : var. flag status pencarian kamar terisi (boolean)
# jumlah_baru : var. input jumlah komplain baru yang ingin dimasukkan (integer)
# total_komplain : var. total jumlah keluhan akumulatif kamar tersebut (integer)
# fungsi mengirimkan nilai db_kamar terbaru
def proses_komplain(db_kamar):
    no_kamar = input("Masukkan Nomor Kamar: ")
    
    i = 0
    ketemu = False
    
    while (i < 20) and (ketemu == False):
        if (db_kamar[i][0] == no_kamar) and (db_kamar[i][2] == "Terisi"):
            ketemu = True  
            jumlah_baru = int(input("Masukkan jumlah komplain baru: "))
            
            if (jumlah_baru >= 0):
                db_kamar[i][11] += jumlah_baru 
                total_komplain = db_kamar[i][11]
                print("Total komplain kamar " + no_kamar + " saat ini: " + str(total_komplain))
                
                if (total_komplain > 5):
                    print("="*40)
                    print("PERINGATAN: Cari aja kos lain!")
                    print("="*40)
            else:
                print("Angka tidak boleh negatif!")
                
        i += 1
        
    if (ketemu == False):
        print("Kamar tidak ditemukan atau sedang kosong.")
        
    return db_kamar

## Fungsi mencari dan memaparkan detail data sewa spesifik berdasarkan nama (case-sensitive) atau nomor kamar
# db_kamar : parameter basis data kamar saat ini (array)
# keyword : var. input kata kunci pencarian berupa nama / nomor kamar (string)
# ditemukan : var. flag status penanda jika data berhasil didapatkan (boolean)
# kamar : var. counter/elemen iterasi untuk tiap data kamar dalam db_kamar (array)
def cari_data_penghuni(db_kamar):
    print("\nINFO: Input harus persis sesuai besar/kecilnya huruf!")
    keyword = input("Masukkan Nama (Persis) atau Nomor Kamar: ")
    ditemukan = False
    
    print("\n=== HASIL PENCARIAN ===")
    for kamar in db_kamar:
        if (kamar[2] == "Terisi"):
            if (keyword == kamar[0]) or (keyword == kamar[3]):
                print("Nama       : " + kamar[3])
                print("Kamar      : " + kamar[0] + " (" + kamar[1] + ")")
                print("Masa Sewa  : " + kamar[4] + " s/d " + kamar[5])
                print("Pembayaran : " + kamar[6] + " (" + kamar[8] + ")")
                print("Keterangan : " + kamar[9])
                print("Total Bayar: Rp" + str(int(kamar[10])))
                print("-" * 25)
                ditemukan = True
                
    if not ditemukan:
        print("Data penyewa tidak ditemukan.")

## Fungsi untuk memfilter penyewa aktif, mengurutkan data dengan Bubble Sort, dan mencetaknya dalam bentuk tabel laporan
# db_kamar : parameter basis data master kamar (array)
# jumlah_aktif : var. counter jumlah kamar dengan status 'Terisi' (integer)
# kamar : var. counter iterasi objek kamar di dalam array (array)
# data_aktif : array menampung kumpulan kamar-kamar yang berstatus terisi saja (array)
# idx_aktif : var. indeks counter pengisian array data_aktif (integer)
# pilihan_sort : var. menyimpan input metode pengurutan (1: Nomor Kamar, 2: Nama) (string)
# n : var. ukuran panjang elemen dari array data_aktif (integer)
# i, j : var. counter pengendali perulangan bersarang algoritma Bubble Sort (integer)
# tukar : var. flag penanda apakah elemen perlu ditukar posisi (boolean)
# temp : var. kontainer penyimpanan sementara saat proses penukaran data (array)
# data : var. counter/objek iterasi cetak tabel laporan (array)
# nama : var. manipulasi string nama untuk perataan tabulasi tabel (string)
def rekap_master_data(db_kamar):
    jumlah_aktif = 0
    for kamar in db_kamar:
        if (kamar[2] == "Terisi"):
            jumlah_aktif += 1
            
    if (jumlah_aktif == 0):
        print("Belum ada data penyewa aktif.")
        return
        
    data_aktif = [None] * jumlah_aktif
    idx_aktif = 0
    for kamar in db_kamar:
        if (kamar[2] == "Terisi"):
            data_aktif[idx_aktif] = kamar
            idx_aktif += 1
            
    print("\nPilih pengurutan data:")
    print("1. Berdasarkan Nomor Kamar")
    print("2. Berdasarkan Nama Penyewa")
    pilihan_sort = input("Pilih (1/2): ")
    
    n = jumlah_aktif
    for i in range(n):
        for j in range(0, n-i-1):
            tukar = False
            if (pilihan_sort == '1'): 
                if (data_aktif[j][0] > data_aktif[j+1][0]):
                    tukar = True
            elif pilihan_sort == '2': 
                if (data_aktif[j][3] > data_aktif[j+1][3]):
                    tukar = True
                    
            if tukar:
                temp = data_aktif[j]
                data_aktif[j] = data_aktif[j+1]
                data_aktif[j+1] = temp
                
    print("\n" + "="*85)
    print("Nama Penyewa\t| No Kamar | Status Kamar | Ket (Denda/Diskon)   | Total Bayar")
    print("="*85)
    for data in data_aktif:
        nama = data[3]
        if (len(nama) < 8):
            nama += "\t\t"
        elif (len(nama) < 16):
            nama += "\t"
        print(nama + "| " + data[0] + "     | " + data[2] + "       | " + data[9] + "\t | Rp" + str(int(data[10])))
    print("="*85)

## Fungsi utama
# database_kamar : var. menampung array database utama 20 kamar (array)
# program : var. status kondisi jalannya perulangan menu utama (boolean)
# pilihan : var. input nomor opsi menu yang dipilih user (string)
def main():
    database_kamar = inisialisasi_database()

    program = True
    
    while (program == True):
        print("\n" + "*"*40)
        print("SISTEM MANAJEMEN KOST (CLI)")
        print("*"*40)
        print("1. Cek Ketersediaan & Denah Kamar")
        print("2. Sewa Kamar Baru")
        print("3. Catat Denda Keterlambatan")
        print("4. Input Komplain Penghuni")
        print("5. Cari Data Penghuni")
        print("6. Rekap Master Data")
        print("7. Checkout / Habis Masa Sewa")  
        print("8. Keluar")
        
        pilihan = input("\nMasukkan pilihan (1-8): ")
        
        if (pilihan == '1'):
            tampilkan_denah(database_kamar)
        elif pilihan == '2':
            database_kamar = sewa_kamar(database_kamar)
        elif pilihan == '3':
            database_kamar = catat_denda_keterlambatan(database_kamar)
        elif pilihan == '4':
            database_kamar = proses_komplain(database_kamar)
        elif pilihan == '5':
            cari_data_penghuni(database_kamar)
        elif pilihan == '6':
            rekap_master_data(database_kamar)
        elif pilihan == '7':
            database_kamar = checkout_kamar(database_kamar)
        elif pilihan == '8':
            print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
            program = False
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()