import pandas as pd

# Data frame 
#df = pd.DataFrame([[1,2,3],[4,5,6],[7,8,9],[10,11,12]], columns = ["A", "B","C"], index=["X", "Y", "Z", "C"])
#print(f"head={df.head(1)}") 
#print(f"tail={df.tail(1)}")
#print(df)
#print(f"index= {df.index}")
#print(df.index.tolist()) #dalam list 

# see information
#print(df.info())
#print(df.describe())
#print(df.nunique()) # to find number unique values
#print(df['A'].unique()) # find with specific columns
#print(df.shape)
#print(df.info())#show us the memory
#print(df.size)

#LOADING IN DATAFRAMES FROM FILES
#using real world data
#coffe = pd.read_csv("./complete-pandas-tutorial/warmup-data/coffee.csv")
#print(coffe.head())

#result = pd.read_parquet("./complete-pandas-tutorial/data/results.parquet")
#print(result.head())

#olympics_data = pd.read_excel("./complete-pandas-tutorial/data/olympics-data.xlsx", sheet_name= "results")
#print(olympics_data.head())

#result = pd.read_parquet("./complete-pandas-tutorial/data/results.parquet")
#bios = pd.read_csv("./complete-pandas-tutorial/data/bios.csv")
#print(bios.to_excel)
#print()
#print(bios.to_parquet)

#coffe = pd.read_csv("./complete-pandas-tutorial/warmup-data/coffee.csv")
#print(f"head = {coffe.head(15)}")
#print(f"tail= {coffe.tail(5)}")
#print("random data")
#print(coffe.sample(10))

#if we want to acces specific values filter by rows and columns coffe.loc[rows, columns]
#print(coffe.head())
#print(coffe.loc[[3,5,13]])
#print(coffe.loc[5:7])
#print(coffe.loc[5:8, ["Day", "Units Sold"]])
#using ILOC is not iclusice but verse versa for loc

#print(coffe.iloc[0:5, [0,1]])

#ERASE THE INDEX 
#coffe.index = coffe["Day"]
#print(coffe.head())

#print(coffe.loc["Monday":"Tuesday"]) #untuk memakai ini harus aktifkan coffe.index = coffe["Day"]
#coffe.loc[rows, columns]
#coffe.iloc[rows, columns] #only using index values 

#if we want specific values 
#coffe.loc[1, "Units Solds"] = 10 # merubah unit sold menjadi 10
#print(coffe.head())

#specifid values part 2
#print("=" "USING iat AND AT ")
#print(coffe.iat[0,0])

#same using
#print(coffe["Day"])
#print(coffe.Day)

#sort the data 
#print(coffe.sort_values("Units Sold", ascending =False)) # dari besar ke kecil
#print(coffe.sort_values(["Units Sold", "Coffee Type"], ascending = False)) # di filter berdasarkan urutan angka dan alphabet 
#print(coffe.sort_values(["Units Sold", "Coffee Type"], ascending = [0,1]))# artinya units sold ga di filter tetapi coffe type di filter 

#for index, row in coffe.iterrows():
##    print(index)
 #   print(row['Units Sold'])
 #   print("\n\n\n\n")

#FILTERING DATA 
#bios = pd.read_csv("./complete-pandas-tutorial/data/bios.csv")
#print(bios.head())
#print("ATHLETE DENGAN TINGGI LEBIH DARI 180")
#print(bios.loc[bios["height_cm"] > 180])
#jika mau lebih spesifik lagi
#print(bios.loc[bios["height_cm"] > 180, ["name", "height_cm"]])
# menggunakan syntax yang lebih simple
#print(bios[bios['height_cm'] > 180][["name", "height_cm"]])
# more specific
#print[(bios["height_cm"] > 180) & (bios["born_country"] == "USA")]
#print(bios[bios["name"].str.contains("Keith")]) # using () karena .cointans() adalah sebuah fungsi
#print(bios[bios["name"].str.contains("keith", case = False)]) # jika k nya kecil

#REGULAR EXPRESIONS IN PANDAS 
# Other cool regex filters

# Find athletes born in cities that start with a vowel:
#vowel_cities = bios[bios['born_city'].str.contains(r'^[AEIOUaeiou]', na=False)] # tanda petik untuk cek huruf petama

# Find athletes with names that contain exactly two vowels:
#two_vowels = bios[bios['name'].str.contains(r'^[^AEIOUaeiou]*[AEIOUaeiou][^AEIOUaeiou]*[AEIOUaeiou][^AEIOUaeiou]*$', na=False)]

# Find athletes with names that have repeated consecutive letters (e.g., "Aaron", "Emmett"):
#repeated_letters = bios[bios['name'].str.contains(r'(.)\1', na=False)]

# Find athletes with names ending in 'son' or 'sen':
#son_sen_names = bios[bios['name'].str.contains(r'son$|sen$', case=False, na=False)]

# Find athletes born in a year starting with '19':
#born_19xx = bios[bios['born_date'].str.contains(r'^19', na=False)]

# Find athletes with names that do not contain any vowels:
#no_vowels = bios[bios['name'].str.contains(r'^[^AEIOUaeiou]*$', na=False)]

# Find athletes whose names contain a hyphen or an apostrophe:
#hyphen_apostrophe = bios[bios['name'].str.contains(r"[-']", na=False)]

# Find athletes with names that start and end with the same letter:
#start_end_same = bios[bios['name'].str.contains(r'^(.).*\1$', na=False, case=False)]

# Find athletes with a born_city that has exactly 7 characters:
#city_seven_chars = bios[bios['born_city'].str.contains(r'^.{7}$', na=False)]

# Find athletes with names containing three or more vowels:
#three_or_more_vowels = bios[bios['name'].str.contains(r'([AEIOUaeiou].*){3,}', na=False)]

# other method USING ISIN 
#print(bios[bios["born_country"].isin(["USE", "FRA", 'GBR'])& (bios["name"].str.startswith("Keith"))] ) 
#USING QUERY FUNCTION  

#print(bios.query("born_country == 'USA' and born_city == 'Seattle' "))

#coffe = pd.read_csv("./complete-pandas-tutorial/warmup-data/coffee.csv")
#print(coffe.head())
#print()
#coffe["price"] = 4.99
#print(coffe.head())

#import numpy as np

# Membuat salinan independen dari DataFrame awal 'coffe'
#coffee = coffe.copy()

# Membuat kolom 'new_price' dengan harga berbeda untuk 'Espresso' vs tipe kopi lainnya
#coffee["new_price"] = np.where(coffee["Coffee Type"] == "Espresso", 3.99, 5.99)

# Memilih beberapa kolom sekaligus dengan satu list tunggal di dalam coffee[...]
#kolom_terpilih = ["Day", "Coffee Type", "Units Sold", "new_price"]
#coffee = coffee[kolom_terpilih].copy()

# Menghitung kolom turunan 'revenue' secara vektorisasi per baris
#coffee["revenue"] = coffee["Units Sold"] * coffee["new_price"]

#print(coffee)

#rename 
#coffee = coffee.rename(columns = {"new_price" : "price"})
#print(coffee)

#import pandas as pd

# Membaca dataset bios dan membuat salinan mandiri
bios = pd.read_csv("./complete-pandas-tutorial/data/bios.csv")
bios_new = bios.copy()

# Mengambil kata pertama dari kolom 'name' sebagai kolom baru 'first_name'
#bios_new["first_name"] = bios_new["name"].str.split(" ").str[0]

# Menutup kutip tunggal 'Keith' dengan benar dan menyimpan hasil filter ke variabel baru
#keith_df = bios_new.query("first_name == 'Keith'")

# Menampilkan hasil filter
#print(keith_df)

#DATETIME 
#bios_new["born_datetime"] = pd.to_datetime(bios_new["born_date"], format ="%Y-%M-%d")   #bisa pakai errors="coerce" agar kalo error bisa program berjalan terus
#print(bios_new)

#bios_new["year"] = bios_new["born_datetime"].dt.year
#print(bios_new[["name", "year"]])


#CONVERTING DATA 
#bios_new.to_csv("./complete-pandas-tutorial/data/bios_new.csv")

#bios_new["height_category"] = bios_new["height_cm"].apply(lambda x : 'short' if x < 165 else ('average' if x < 185 else "tall"))
#print(bios_new)

#penulisan yang lainnya 
#bios_new["height_category"] = bios_new["height_cm"].apply(
#    lambda x: "short"
#    if x < 165
#    else ("medium" if x < 175 else ("average" if x < 185 else "tall"))
#)                 
#print(bios_new)

#CATEGORIZE ATHELETE 
#def categorize_athlete(row):
    # 1. Lightweight: tinggi < 175 dan berat < 70
#    if row["height_cm"] < 175 and row["weight_kg"] < 70:
#        return "Lightweight"
    # 2. MiddleWeight: perbaikan typo nama kolom 'height_cm' dan 'weight_kg'
#    elif row["height_cm"] < 185 or row["weight_kg"] <= 80:
#        return "MiddleWeight"
    # 3. HeavyWeight: sisanya
#    else:
#        return "HeavyWeight"


#bios_new["Category"] = bios_new.apply(categorize_athlete, axis=1)
#print(bios_new)

#======================MERGING AND CONCANATING DATA================
noc = pd.read_csv("complete-pandas-tutorial\data\noc_regions.csv") 
print(bios_new.head())