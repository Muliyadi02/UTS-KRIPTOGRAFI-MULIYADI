import hashlib
import os

def hitung_hash(file_path, algoritma):
    hash_obj = algoritma()

    with open(file_path, 'rb') as file:
        for blok in iter(lambda: file.read(4096), b''):
            hash_obj.update(blok)

    return hash_obj.hexdigest()


def cek_integritas(file_asli, file_modifikasi):
    md5_asli = hitung_hash(file_asli, hashlib.md5)
    md5_modif = hitung_hash(file_modifikasi, hashlib.md5)

    sha_asli = hitung_hash(file_asli, hashlib.sha256)
    sha_modif = hitung_hash(file_modifikasi, hashlib.sha256)

    print("\n========== HASH MD5 ==========")
    print("File Asli       :", md5_asli)
    print("File Modifikasi :", md5_modif)

    print("\n======== HASH SHA-256 ========")
    print("File Asli       :", sha_asli)
    print("File Modifikasi :", sha_modif)

    print("\n====== HASIL PERBANDINGAN ======")

    if md5_asli == md5_modif:
        print("MD5      : File Sama")
    else:
        print("MD5      : File Berbeda")

    if sha_asli == sha_modif:
        print("SHA-256  : File Sama")
    else:
        print("SHA-256  : File Berbeda")

    if sha_asli == sha_modif:
        print("\nSTATUS : Integritas File Terjaga")
    else:
        print("\nSTATUS : Integritas File Berubah")


print("PROGRAM CEK INTEGRITAS FILE")
print("-" * 35)

file1 = input("Masukkan nama file asli       : ")
file2 = input("Masukkan nama file modifikasi : ")

if not os.path.exists(file1):
    print("File asli tidak ditemukan!")
elif not os.path.exists(file2):
    print("File modifikasi tidak ditemukan!")
else:
    cek_integritas(file1, file2)