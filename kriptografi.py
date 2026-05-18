import hashlib

# Database sederhana
database = {}

# Fungsi untuk membuat hash SHA-256
def hash_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Menu Registrasi
def registrasi():
    print("\n=== MENU REGISTRASI USER ===")

    username = input("Masukkan Username Baru: ")
    password = input("Masukkan Password Baru: ")

    hash_password = hash_sha256(password)

    # Simpan ke database
    database[username] = hash_password

    print("\n--- DATA REGISTRASI ---")
    print("Username     :", username)
    print("Hash SHA-256 :", hash_password)

    print("----------------------------")
    print("Status: Registrasi Berhasil!")

# Menu Login
def login():
    print("\n=== MENU LOGIN USER ===")

    username = input("Masukkan Username: ")
    password = input("Masukkan Password: ")

    hash_input = hash_sha256(password)

    print("\n--- PROSES VERIFIKASI ---")

    if username in database:

        hash_database = database[username]

        print("Hash Input    :", hash_input)
        print("Hash Database :", hash_database)

        if hash_input == hash_database:
            print(f"\nStatus Login: BERHASIL! Selamat datang, {username}.")
        else:
            print("\nStatus Login: GAGAL! Password salah.")

    else:
        print("Username tidak ditemukan!")

# Program utama
while True:

    print("\n======================")
    print(" SISTEM LOGIN SHA-256 ")
    print("======================")

    print("1. Registrasi")
    print("2. Login")
    print("3. Keluar")

    pilihan = input("Pilih menu (1-3): ")

    if pilihan == "1":
        registrasi()

    elif pilihan == "2":
        login()

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia!")