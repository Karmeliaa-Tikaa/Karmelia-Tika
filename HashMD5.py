import hashlib
print("=== DATA AWAL USER ===")

nama = input("Nama  : ")
email = input("Email : ")
hp = input("No HP : ")

data_awal = nama + email + hp

hash_awal = hashlib.md5(data_awal.encode()).hexdigest()

print("\n=== HASH DATA AWAL ===")
print("Hash MD5 Awal :", hash_awal)

print("\n=== DATA BARU USER ===")

nama2 = input("Nama  : ")
email2 = input("Email : ")
hp2 = input("No HP : ")

data_baru = nama2 + email2 + hp2

hash_baru = hashlib.md5(data_baru.encode()).hexdigest()

print("\n=== HASH DATA BARU ===")
print("Hash MD5 Baru :", hash_baru)

print("\n=== PERBANDINGAN HASH ===")

print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

if hash_awal == hash_baru:
    print("\nStatus : Data tidak berubah")
else:
    print("\nStatus : Data telah berubah")