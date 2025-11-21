print("=== MENU MAKANAN WARUNG AMBA ===")

menu = {
    "1": ("Nasi Goreng", 10000),
    "2": ("Mie Ayam", 7000),
    "3": ("Nasi Padang", 10000),
    "4": ("Es Teh", 2000),
    "5": ("Es Jeruk", 3000)
}

print("\nMenu Makanan:")
for key, value in menu.items():
    print(f"{key}. {value[0]:12} - {value[1]}")

pesanan = []  # menyimpan semua pesanan

while True:
    pilih = input("\nPilih menu (1-5) atau 0 untuk selesai: ")

    if pilih == "0":
        break

    if pilih not in menu:
        print("❌ Pilihan tidak valid! Silakan pilih angka 1-5.")
        continue

    nama, harga = menu[pilih]
    print("Kamu memilih:", nama)

    # Error handling jumlah
    while True:
        try:
            jumlah = int(input("Jumlah pesanan: "))
            if jumlah > 0:
                break
            else:
                print("❌ Jumlah harus lebih dari 0!")
        except ValueError:
            print("❌ Masukkan angka yang valid!")

    pesanan.append((nama, harga, jumlah))
    print("✔ Pesanan ditambahkan!")

# Jika tidak ada pesanan
if not pesanan:
    print("\nTidak ada pesanan. Terima kasih!")
    exit()

print("\n=== STRUK PEMBAYARAN ===")
total_semua = 0

for nama, harga, jumlah in pesanan:
    subtotal = harga * jumlah
    total_semua += subtotal
    print(f"{nama:12} x{jumlah} = {subtotal}")

print("--------------------------")
print("Subtotal :", total_semua)

# ======== Diskon ========
diskon = 0

if total_semua >= 50000:
    diskon = int(total_semua * 0.10)
    print("Diskon 10% :", diskon)
elif total_semua >= 30000:
    diskon = int(total_semua * 0.05)
    print("Diskon 5%  :", diskon)
else:
    print("Diskon     : Tidak ada")

total_bayar = total_semua - diskon

print("--------------------------")
print("Total Bayar:", total_bayar)
print("==========================")
print("Terima kasih sudah memesan!")
