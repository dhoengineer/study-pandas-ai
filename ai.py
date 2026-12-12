"""
MODUL BELAJAR PANDAS UNTUK PEMULA
=================================

Daftar modul:
    0. Persiapan
    1. Dasar DataFrame
    2. Melihat informasi data
    3. Membaca file (CSV, Parquet, Excel)
    4. Mengambil data: loc, iloc, at, iat
    5. Mengurutkan dan perulangan baris
    6. Memfilter data (kondisi, teks, regex, isin, query)
    7. Membuat, menghitung, dan mengganti nama kolom
    8. Teks dan tanggal (datetime)
    9. Kategori dengan apply()
   10. Menyimpan / mengonversi data
   11. Menggabungkan data: merge dan concat
   12. Menangani data kosong (NaN)
   13. Agregasi: value_counts, groupby, pivot
   14. Fungsi lanjutan: shift, rank, cumsum, rolling
   15. Fitur baru: backend PyArrow dan pivot_table
   16. Latihan

Cara pakai:
    pip install pandas numpy pyarrow openpyxl

    Data berasal dari repo "KeithGalli/complete-pandas-tutorial" (GitHub).
    Letakkan file ini DI SEBELAH folder "complete-pandas-tutorial"
    (atau di dalam folder itu). File bisa dijalankan dari lokasi mana pun.
    Folder "hasil" akan dibuat di sebelah file ini.

    Tanda "# %%" membuat kode bisa dijalankan per bagian di VS Code,
    Spyder, atau PyCharm Professional. Jalankan berurutan dari atas,
    karena bagian bawah memakai variabel dari bagian atas.
"""

# %% 0. PERSIAPAN
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

# Regex dengan tanda kurung () di str.contains memunculkan peringatan.
# Hasilnya tetap benar, jadi peringatan khusus itu kita sembunyikan.
warnings.filterwarnings("ignore", message=".*has match groups.*")

# Cari data berdasarkan lokasi file ini, bukan lokasi terminal
try:
    BASE = Path(__file__).resolve().parent
except NameError:  # __file__ tidak ada di Jupyter / mode interaktif
    BASE = Path.cwd()

FOLDER = BASE / "complete-pandas-tutorial"
if not FOLDER.exists():
    FOLDER = BASE  # file ini berada di dalam folder tutorial
FILE_KOPI = FOLDER / "warmup-data" / "coffee.csv"
FOLDER_DATA = FOLDER / "data"

# Semua file hasil disimpan di sini agar data asli tidak tertimpa
FOLDER_HASIL = BASE / "hasil"
FOLDER_HASIL.mkdir(exist_ok=True)


# Untuk mengurutkan hari sesuai kalender, bukan abjad
URUTAN_HARI = ["Monday", "Tuesday", "Wednesday", "Thursday",
               "Friday", "Saturday", "Sunday"]


def judul(teks):
    """Mencetak judul agar output di terminal mudah dibaca."""
    print(f"\n{'=' * 15} {teks} {'=' * 15}")


# %% 1. DASAR DATAFRAME
# DataFrame = tabel yang punya baris (index) dan kolom (columns)
judul("1. DASAR DATAFRAME")

df = pd.DataFrame(
    [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]],
    columns=["A", "B", "C"],
    index=["X", "Y", "Z", "C"],  # label baris "C" tidak sama dengan kolom "C"
)

print(df)
print(df.head(1))         # baris paling atas
print(df.tail(1))         # baris paling bawah
print(df.index)           # label baris
print(df.index.tolist())  # label baris dalam bentuk list


# %% 2. MELIHAT INFORMASI DATA
judul("2. INFORMASI DATA")

df.info()                # tipe data dan memori (sudah mencetak sendiri)
print(df.describe())     # ringkasan statistik
print(df.nunique())      # jumlah nilai unik tiap kolom
print(df["A"].unique())  # daftar nilai unik pada satu kolom
print(df.shape)          # (jumlah baris, jumlah kolom)
print(df.size)           # jumlah seluruh sel


# %% 3. MEMBACA FILE
judul("3. MEMBACA FILE")

coffee = pd.read_csv(FILE_KOPI)
bios = pd.read_csv(FOLDER_DATA / "bios.csv")

# Parquet butuh pyarrow, Excel butuh openpyxl
results = pd.read_parquet(FOLDER_DATA / "results.parquet")
olympics_excel = pd.read_excel(
    FOLDER_DATA / "olympics-data.xlsx", sheet_name="results"
)

print(coffee.head())       # 5 baris pertama (default)
print(coffee.tail(5))      # 5 baris terakhir
print(coffee.sample(10))   # 10 baris acak
print(results.head())
print(olympics_excel.head())


# %% 4. MENGAMBIL DATA: loc, iloc, at, iat
# loc  -> memakai LABEL,  batas akhir IKUT diambil (inklusif)
# iloc -> memakai POSISI, batas akhir TIDAK diambil (eksklusif)
# Pola: data.loc[baris, kolom]
judul("4. loc DAN iloc")

print(coffee.loc[[3, 5, 13]])                       # baris tertentu
print(coffee.loc[5:7])                              # label 5, 6, 7
print(coffee.loc[5:8, ["Day", "Units Sold"]])       # baris + kolom
print(coffee.iloc[0:5, [0, 1]])                     # posisi 0 sampai 4

# Mengganti index dengan nama hari (pakai salinan agar 'coffee' tetap utuh)
kopi_per_hari = coffee.set_index("Day")
print(kopi_per_hari.loc["Monday":"Tuesday"])

# Mengubah satu nilai
latihan = coffee.copy()
latihan.loc[1, "Units Sold"] = 10
print(latihan.head())

# at dan iat: mengambil SATU nilai saja
judul("at DAN iat")
print(coffee.at[0, "Day"])  # at  -> label
print(coffee.iat[0, 0])     # iat -> posisi

# Dua cara mengambil satu kolom
print(coffee["Day"])
print(coffee.Day)  # hanya bisa jika nama kolom tanpa spasi


# %% 5. MENGURUTKAN DAN PERULANGAN BARIS
judul("5. SORTING")

# Dari besar ke kecil
print(coffee.sort_values("Units Sold", ascending=False))

# Dua kolom: urut Units Sold dulu, jika sama baru urut Coffee Type
print(coffee.sort_values(["Units Sold", "Coffee Type"], ascending=False))

# ascending=[False, True]:
# Units Sold dari besar ke kecil, Coffee Type dari A ke Z
print(coffee.sort_values(["Units Sold", "Coffee Type"], ascending=[False, True]))

# iterrows(): membaca baris satu per satu.
# Lambat untuk data besar, jadi utamakan operasi per kolom.
for index, row in coffee.head(3).iterrows():
    print(index, row["Units Sold"])


# %% 6. MEMFILTER DATA
judul("6. FILTERING")

# Tinggi lebih dari 180 cm
print(bios.loc[bios["height_cm"] > 180].head())
print(bios.loc[bios["height_cm"] > 180, ["name", "height_cm"]].head())
print(bios[bios["height_cm"] > 180][["name", "height_cm"]].head())

# Dua syarat: & (dan), | (atau). Tiap syarat WAJIB diberi tanda kurung.
print(bios[(bios["height_cm"] > 180) & (bios["born_country"] == "USA")].head())

# Mencari teks
print(bios[bios["name"].str.contains("Keith", na=False)].head())
print(bios[bios["name"].str.contains("keith", case=False, na=False)].head())

# isin(): cocok dengan salah satu isi list
print(bios[
    bios["born_country"].isin(["USA", "FRA", "GBR"])
    & bios["name"].str.startswith("Keith", na=False)
].head())

# query(): filter dengan penulisan seperti kalimat
print(bios.query("born_country == 'USA' and born_city == 'Seattle'").head())


# %% 6b. REGULAR EXPRESSION (REGEX)
# Simbol dasar:
#   ^ awal teks        $ akhir teks       . karakter apa saja
#   [abc] salah satu   [^abc] selain itu  |  atau
#   * nol atau lebih   {7} tepat 7 kali   \1 ulangi isi kurung pertama
# na=False artinya data kosong dianggap tidak cocok
# Catatan: [AEIOUaeiou] dan [a-z] tidak mengenali huruf beraksen (á, é, ö),
# jadi "György Pál" ikut terhitung sebagai nama tanpa vokal.
judul("6b. REGEX")

nama = bios["name"]
kota = bios["born_city"]

# Kota lahir diawali huruf vokal
vowel_cities = bios[kota.str.contains(r"^[AEIOUaeiou]", na=False)]

# Nama dengan tepat dua huruf vokal
two_vowels = bios[nama.str.contains(
    r"^[^AEIOUaeiou]*[AEIOUaeiou][^AEIOUaeiou]*[AEIOUaeiou][^AEIOUaeiou]*$",
    na=False,
)]

# Huruf kembar berurutan, contoh: Aaron, Emmett
repeated_letters = bios[nama.str.contains(r"([a-z])\1", case=False, na=False)]

# Nama diakhiri 'son' atau 'sen'
son_sen_names = bios[nama.str.contains(r"son$|sen$", case=False, na=False)]

# Lahir pada tahun yang diawali '19'
born_19xx = bios[bios["born_date"].str.contains(r"^19", na=False)]

# Nama tanpa huruf vokal
no_vowels = bios[nama.str.contains(r"^[^AEIOUaeiou]*$", na=False)]

# Nama mengandung tanda hubung atau apostrof
hyphen_apostrophe = bios[nama.str.contains(r"[-']", na=False)]

# Huruf awal dan akhir sama
start_end_same = bios[nama.str.contains(r"^(.).*\1$", case=False, na=False)]

# Nama kota tepat 7 karakter
city_seven_chars = bios[kota.str.contains(r"^.{7}$", na=False)]

# Nama dengan tiga huruf vokal atau lebih
three_or_more_vowels = bios[nama.str.contains(
    r"(?:[AEIOUaeiou].*){3,}", na=False
)]

hasil_regex = {
    "Kota diawali vokal": vowel_cities,
    "Tepat dua vokal": two_vowels,
    "Huruf kembar": repeated_letters,
    "Akhiran son/sen": son_sen_names,
    "Lahir 19xx": born_19xx,
    "Tanpa vokal": no_vowels,
    "Ada - atau '": hyphen_apostrophe,
    "Awal = akhir": start_end_same,
    "Kota 7 karakter": city_seven_chars,
    "Tiga vokal atau lebih": three_or_more_vowels,
}
for keterangan, data in hasil_regex.items():
    print(f"{keterangan}: {len(data)} baris")


# %% 7. MEMBUAT, MENGHITUNG, DAN MENGGANTI NAMA KOLOM
judul("7. KOLOM BARU")

# .copy() membuat salinan mandiri
contoh_harga = coffee.copy()
contoh_harga["price"] = 4.99  # satu harga untuk semua baris
print(contoh_harga.head())

# np.where(kondisi, nilai_jika_benar, nilai_jika_salah)
coffee["new_price"] = np.where(coffee["Coffee Type"] == "Espresso", 3.99, 5.99)

# Perhitungan langsung antar kolom (vektorisasi, tanpa perulangan)
coffee["revenue"] = coffee["Units Sold"] * coffee["new_price"]
print(coffee)

# Memilih beberapa kolom: perhatikan kurung siku ganda
kolom_terpilih = ["Day", "Coffee Type", "Units Sold", "new_price"]
print(coffee[kolom_terpilih].head())

# Mengganti nama kolom (hasilnya DataFrame baru)
print(coffee.rename(columns={"new_price": "price"}).head())


# %% 8. TEKS DAN TANGGAL
judul("8. TEKS DAN DATETIME")

bios_new = bios.copy()

# Kata pertama dari nama
bios_new["first_name"] = bios_new["name"].str.split(" ").str[0]
print(bios_new.query("first_name == 'Keith'").head())

# Format tanggal: %Y = tahun, %m = BULAN, %d = hari (%M artinya menit!)
# errors="coerce": tanggal yang rusak menjadi kosong, program tidak berhenti
bios_new["born_datetime"] = pd.to_datetime(
    bios_new["born_date"], format="%Y-%m-%d", errors="coerce"
)

# .dt dipakai untuk mengambil bagian dari tanggal
# Int64 (huruf I besar) = bilangan bulat yang boleh kosong
bios_new["year_born"] = bios_new["born_datetime"].dt.year.astype("Int64")
bios_new["month_born"] = bios_new["born_datetime"].dt.month.astype("Int64")
print(bios_new[["name", "year_born", "month_born"]].head())


# %% 9. KATEGORI DENGAN apply()
judul("9. apply DAN lambda")

# lambda = fungsi singkat. pd.isna(x) mengecek data kosong lebih dulu,
# supaya tinggi yang kosong tidak salah masuk kategori "tall".
bios_new["height_category"] = bios_new["height_cm"].apply(
    lambda x: np.nan if pd.isna(x)
    else "short" if x < 165
    else "average" if x < 185
    else "tall"
)

# Versi empat kategori
bios_new["height_category_4"] = bios_new["height_cm"].apply(
    lambda x: np.nan if pd.isna(x)
    else "short" if x < 165
    else "medium" if x < 175
    else "average" if x < 185
    else "tall"
)


def categorize_athlete(row):
    """Kategori berdasarkan tinggi DAN berat (dibaca per baris)."""
    tinggi = row["height_cm"]
    berat = row["weight_kg"]

    if pd.isna(tinggi) or pd.isna(berat):
        return "Unknown"
    if tinggi < 175 and berat < 70:
        return "Lightweight"
    # 'or': cukup SALAH SATU syarat terpenuhi
    if tinggi < 185 or berat <= 80:
        return "Middleweight"
    return "Heavyweight"


# axis=1 artinya fungsi dijalankan untuk setiap BARIS
bios_new["Category"] = bios_new.apply(categorize_athlete, axis=1)
print(bios_new[["name", "height_cm", "weight_kg",
                "height_category", "Category"]].head(10))


# %% 10. MENYIMPAN / MENGONVERSI DATA
judul("10. MENYIMPAN DATA")

# index=False: nomor baris tidak ikut disimpan
bios_new.to_csv(FOLDER_HASIL / "bios_new.csv", index=False)
bios_new.to_parquet(FOLDER_HASIL / "bios_new.parquet", index=False)
# Excel lambat untuk data besar, jadi contoh ini hanya 1000 baris
bios_new.head(1000).to_excel(FOLDER_HASIL / "bios_contoh.xlsx", index=False)
print(f"File tersimpan di folder: {FOLDER_HASIL}")


# %% 11. MERGE DAN CONCAT
judul("11. MERGE DAN CONCAT")

noc = pd.read_csv(FOLDER_DATA / "noc_regions.csv")
print(noc.columns)  # selalu cek nama kolom sebelum merge

# Left merge: semua baris bios dipertahankan, lalu dicocokkan dengan noc.
# bios juga punya kolom "NOC", jadi kolom dari tabel kanan diberi akhiran.
bios_merged = pd.merge(
    bios,
    noc[["NOC", "region"]],
    left_on="born_country",
    right_on="NOC",
    how="left",
    suffixes=("", "_ref"),
)
bios_merged = bios_merged.rename(columns={"region": "born_country_full"})
print(bios_merged[["name", "born_country", "born_country_full"]].head())

# Setelah merge, selalu cek baris yang tidak menemukan pasangan.
# Contoh: bios menulis SGP, sedangkan noc_regions menulis SIN.
tak_cocok = bios_merged[
    bios_merged["born_country"].notna()
    & bios_merged["born_country_full"].isna()
]
print(f"Tidak cocok: {len(tak_cocok)} baris")
print(tak_cocok["born_country"].value_counts().head())

# concat: menumpuk tabel ke bawah
usa = bios[bios["born_country"] == "USA"].copy()
gbr = bios[bios["born_country"] == "GBR"].copy()
usa_gbr = pd.concat([usa, gbr])
print(usa_gbr.shape)

# merge dengan kolom kunci yang namanya sama
combined_df = pd.merge(results, bios, on="athlete_id", how="left")
print(combined_df.head())


# %% 12. MENANGANI DATA KOSONG (NaN)
judul("12. DATA KOSONG")

kosong = pd.read_csv(FILE_KOPI)
# float agar kolom bisa menampung NaN dan angka desimal
kosong["Units Sold"] = kosong["Units Sold"].astype(float)
kosong.loc[[2, 3], "Units Sold"] = np.nan  # sengaja dikosongkan

print(kosong.isna().sum())         # jumlah data kosong tiap kolom
print(kosong["Units Sold"].isna())   # True jika kosong
print(kosong["Units Sold"].notna())  # True jika ada isinya

# Cara 1: isi dengan angka tetap
print(kosong.fillna({"Units Sold": 10000}).head())

# Cara 2: isi dengan rata-rata
rata_rata = kosong["Units Sold"].mean()
print(kosong.fillna({"Units Sold": rata_rata}).head())

# Cara 3: interpolasi (diperkirakan dari nilai sebelum dan sesudahnya).
# Catatan: data ini berselang-seling Espresso/Latte, jadi interpolasi
# sebaiknya dilakukan per jenis kopi.
terisi = kosong.copy()
terisi["Units Sold"] = (
    terisi.groupby("Coffee Type")["Units Sold"]
    .transform(lambda s: s.interpolate())
)
print(terisi.head())

# Cara 4: hapus baris yang kosong
print(kosong.dropna())  # kosong di kolom mana pun
print(kosong.dropna(subset=["Units Sold"]))  # kosong di kolom tertentu
# Jangan menulis: x = x.dropna(inplace=True), karena x akan menjadi None


# %% 13. AGREGASI DATA
judul("13. AGREGASI")

# value_counts(): menghitung kemunculan tiap nilai
print(bios["born_city"].value_counts().head())
print(bios[bios["born_country"] == "USA"]["born_region"].value_counts().head())

# groupby(): kelompokkan, lalu hitung
total_per_kopi = coffee.groupby("Coffee Type")["Units Sold"].sum()
print(total_per_kopi)
print(total_per_kopi.mean())  # rata-rata dari total tiap jenis kopi

# agg(): beda kolom, beda jenis hitungan
print(coffee.groupby(["Coffee Type", "Day"]).agg(
    {"Units Sold": "sum", "new_price": "mean"}
))

# pivot(): mengubah susunan tabel (pasangan index + kolom harus unik)
pivot = coffee.pivot(index="Day", columns="Coffee Type", values="revenue")
pivot = pivot.reindex(URUTAN_HARI)  # tanpa ini, hari diurutkan abjad
print(pivot)
print(pivot.sum(axis=1))  # total ke samping (per hari)

# Jumlah atlet per tahun dan bulan lahir.
# reset_index() mengubah index hasil groupby menjadi kolom biasa.
atlet_per_bulan = (
    bios_new.groupby(["year_born", "month_born"])["name"]
    .count()
    .reset_index()
    .sort_values("name", ascending=False)
)
print(atlet_per_bulan.head())


# %% 14. FUNGSI LANJUTAN
judul("14. shift, rank, cumsum, rolling")

# shift(n): ambil nilai n baris di atasnya.
# groupby + shift(1) = baris sebelumnya untuk jenis kopi yang SAMA.
# (shift(2) juga bisa, tetapi salah jika ada satu baris yang hilang.)
coffee["yesterday_revenue"] = coffee.groupby("Coffee Type")["revenue"].shift(1)

# Persentase perubahan = (hari ini / kemarin - 1) x 100
coffee["pct_change"] = (coffee["revenue"] / coffee["yesterday_revenue"] - 1) * 100
print(coffee)

# rank(ascending=False): yang paling tinggi mendapat peringkat 1
bios_new["height_rank"] = bios_new["height_cm"].rank(ascending=False)
print(bios_new[["name", "height_cm", "weight_kg", "height_rank"]]
      .sort_values("height_rank")
      .head(10))

# cumsum(): jumlah berjalan (kumulatif)
coffee["cumulative_revenue"] = coffee["revenue"].cumsum()
print(coffee)

# rolling(3).sum(): total 3 hari terakhir
latte = coffee[coffee["Coffee Type"] == "Latte"].copy()
latte["3day"] = latte["Units Sold"].rolling(3).sum()
print(latte[["Day", "Units Sold", "3day"]])  # 2 baris awal memang NaN


# %% 15. FITUR BARU: PYARROW DAN pivot_table
judul("15. PYARROW DAN pivot_table")

results_numpy = pd.read_csv(FOLDER_DATA / "results.csv")
results_arrow = pd.read_csv(
    FOLDER_DATA / "results.csv", engine="pyarrow", dtype_backend="pyarrow"
)

# Bandingkan pemakaian memori (dalam MB)
for label, data in [("NumPy", results_numpy), ("PyArrow", results_arrow)]:
    memori = data.memory_usage(deep=True).sum() / 1024**2
    print(f"{label}: {memori:.1f} MB")

# pivot_table(): seperti pivot, tetapi bisa merangkum data yang berulang
pivot_table = pd.pivot_table(
    coffee,
    values="Units Sold",
    index="Day",
    columns="Coffee Type",
    aggfunc="sum",
    margins=True,          # tambahkan baris dan kolom total
    margins_name="Total",
)
pivot_table = pivot_table.reindex(URUTAN_HARI + ["Total"])
print(pivot_table)


# %% 16. LATIHAN (coba kerjakan sendiri di bawah ini)
# 1. Tampilkan 3 baris kopi dengan revenue tertinggi.
# 2. Cari atlet kelahiran FRA dengan tinggi di atas 190 cm.
# 3. Hitung total revenue tiap jenis kopi.
# 4. Cari 5 negara kelahiran atlet terbanyak.
# 5. Buat kolom "status": "ramai" jika Units Sold >= 35, selain itu "sepi".
