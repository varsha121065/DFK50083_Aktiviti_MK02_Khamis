data_mentah = " b001:mUdaHnya pYtHon:39.90:5 , b002:bElAjAr dAtA sCieNce:49.90:2 , b003:aSaS a.i. uNtUk pEmUlA:55.00:0 "

data_mentah = data_mentah.strip()

senarai_buku = data_mentah.split(",")

data_bersih = []

print("========== BAHAGIAN 1 ==========")

for buku in senarai_buku:

    buku = buku.strip()

    maklumat = buku.split(":")

    id_buku = maklumat[0].strip().upper()
    tajuk = maklumat[1].strip().title()
    harga = float(maklumat[2])
    stok = int(maklumat[3])

    data_bersih.append((id_buku, tajuk, harga, stok))

    print(id_buku, tajuk, harga, stok)


inventori = {}

for item in data_bersih:

    id_buku = item[0]
    tajuk = item[1]
    harga = item[2]
    stok = item[3]

    inventori[id_buku] = (tajuk, harga, stok)

print("\n========== INVENTORI AWAL ==========")

for key, value in inventori.items():
    print(key, ":", value)


tajuk, harga, stok = inventori["B002"]

inventori["B002"] = (tajuk, harga, stok + 10)

print("\nInventori selepas tambah stok B002:")

for key, value in inventori.items():
    print(key, ":", value)


genre_haziq = {"Teknologi", "Sains", "Biografi", "Fiksyen"}

genre_siti = {
    "Masakan",
    "Sains",
    "Novel",
    "Teknologi",
    "Kesihatan"
}

genre_sama = genre_haziq.intersection(genre_siti)

genre_haziq_sahaja = genre_haziq.difference(genre_siti)

semua_genre = genre_haziq.union(genre_siti)


pesanan_pelanggan = ["B001", "B003", "B001", "B999"]

jumlah_bil = 0.0

buku_gagal_dibeli = []

print("\n========== PEMPROSESAN PESANAN ==========")

for id_buku in pesanan_pelanggan:

    if id_buku not in inventori:

        print("Ralat: Buku", id_buku, "tidak wujud!")

        buku_gagal_dibeli.append(id_buku)

    else:

        tajuk, harga, stok = inventori[id_buku]

        if stok > 0:

            jumlah_bil += harga

            stok -= 1

            inventori[id_buku] = (tajuk, harga, stok)

            print(id_buku, "-", tajuk, "berjaya dibeli.")

        else:

            print("Maaf, Buku", tajuk, "telah habis stok!")

            buku_gagal_dibeli.append(id_buku)


print("\n========================================")
print("HASIL AKHIR")
print("========================================")

print("\n1. Inventori Akhir")

for key, value in inventori.items():
    print(key, ":", value)

print("\n2. Analisis Set")

print("Genre sama:", genre_sama)
print("Genre Haziq sahaja:", genre_haziq_sahaja)
print("Semua genre:", semua_genre)

print("\n3. Jumlah Bil")
print("RM {:.2f}".format(jumlah_bil))

print("\n4. Buku Gagal Dibeli")
print(buku_gagal_dibeli)