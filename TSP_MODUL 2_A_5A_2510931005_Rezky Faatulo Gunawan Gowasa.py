print ("Nama               : Rezky Faatulo Gunawan Gowasa")
print ("NIM                : 2510931005")
print ("Kelompok           : 5A")
print ("Assiten Pembimbing : Muhammad Farhan")
print ("")
print ("SELAMAT DATANG DI SUPERMARKET HELLOMART")
print ("SEKARANG ANDA BERADA DI BAGIAN PEMBAYARAN")
print ("SILAHKAN ISI DATA BERIKUT UNTUK MENGETAHUI TOTAL BELANJA ANDA")
ABC = input("Masukan 3 Digit NIM Anda :  ") 
ABC1 = int(ABC) * 1000
print (f"Total Belanja Anda = Rp.{ABC1}")
print ("")
print ("Supermarket HelloMart Menerapkan Sistem Membership Dan Akan Mendapat Diskon Dengan ketentuan")
print ("Apakah Anda Sudah Terdaftar sebagai Member Dari Toko Kami?")
print("Untuk Mengetahuinya Isi Data Berikut")
D = input("Masukan 1 Digit NIM anda :")
if 1<= int (D) <= 4 : 
    print ("Anda Merupakan Pelanggan Kategori SILVER Membership")
    print ("Anda Berhak Mendapat Diskon Sebesar 5 % Dari Total Belanja Anda")
    discount = (5/100) * ABC1
    belanja_setelah_discount = ABC1-discount 
    print (f"Diskon = Rp.{discount}")
    print (F"Total Belanja Setelah Diskon = Rp.{belanja_setelah_discount}")
elif 5<= int (D) <=7 :
    print ("Anda Merupakan Pelanggan Kategori GOLD Membership")
    print ("Anda Berhak Mendapat Diskon Sebesar 10 % Dari Total Belanja Anda")
    discount = (10/100) * ABC1
    belanja_setelah_discount = ABC1-discount
    print (f"Diskon = Rp.{discount}")
    print (F"Total Belanja Setelah Diskon = Rp.{belanja_setelah_discount}")
elif 8<= int (D) <= 9 :
    print("Anda Merupakan Pelanggan Kategori PLATINUM Membership")
    print ("Anda Berhak Mendapat Diskon Sebesar 15 % Dari Total Belanja Anda")
    discount = (15/100) * ABC1
    belanja_setelah_discount = ABC1-discount
    print (f"Diskon = Rp.{discount}")
    print (F"Total Belanja Setelah Diskon = Rp.{belanja_setelah_discount}")
else :
    print ("Anda Belum Terdaftar Sebagai Member")
    print ("Oleh Sebab Itu Anda Tidak Mendapat Diskon")
    discount= 0
    belanja_setelah_discount= ABC1-discount
    print (f"Diskon = Rp.{discount}")
    print (F"Total Belanja Setelah Diskon = Rp.{belanja_setelah_discount}")
print ("")

Metode_Pembayaran = input ("Pilih Metode Pembayaran Anda (Tunai/QRIS/Debit):")
if str (Metode_Pembayaran) == ("Tunai") :
    print (f"Berikut Total Belanja Anda = Rp.{belanja_setelah_discount}")
elif str (Metode_Pembayaran) == ("QRIS") : 
    Admin = 2500
    belanja_menggunakan_qris = belanja_setelah_discount + Admin
    print (f"Pembayaran Dengan Metode QRIS Dikenai Biaya Tambahan Sebesar = Rp.{Admin}")
    print ("Oleh Sebab Itu")
    print (f"Berikut Total Belanja Anda = Rp.{belanja_menggunakan_qris}")
elif str (Metode_Pembayaran) == ("Debit") :
    Admin = 5000
    belanja_menggunakan_debit = belanja_setelah_discount + Admin
    print (f"Pembayaran Dengan Metode QRIS Dikenai Biaya Tambahan Sebesar = Rp.{Admin}")
    print ("Oleh Sebab Itu")
    print (f"Berikut Total Belanja Anda = Rp.{belanja_menggunakan_debit}")
print ("")
print ("TERIMAKASIH SUDAH BERBELANJA DI SUPERMARKET HELLOMART")


