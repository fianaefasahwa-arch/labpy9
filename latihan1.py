txt = 'Hello World'

jumlah_karakter = len(txt)
print("Jumlah karakter:", jumlah_karakter)

karakter_terakhir = txt[-1]
print("Karakter terakhir:", karakter_terakhir)

# (index dimulai dari 0)
substring = txt[2:5]
print("Index 2 sampai 4:", substring)

tanpa_spasi = txt.replace(" ", "")
print("Tanpa spasi:", tanpa_spasi)

huruf_besar = txt.upper()
print("Huruf besar:", huruf_besar)

huruf_kecil = txt.lower()
print("Huruf kecil:", huruf_kecil)

ganti_karakter = txt.replace("H", "J")
print("Ganti H dengan J:", ganti_karakter)
