import pandas as pd

AVOTS = "dati/Student_Depression_Dataset.csv"
REZULTATS = "tirs.csv"

# chitaem s utf-8-sig potomu chto v nachale fajla est nevidimyj simvol BOM i bez etogo pervaja kolonka nazyvaetsja "﻿Gender" a ne "Gender"
df = pd.read_csv(AVOTS, encoding="utf-8-sig")
sakuma = len(df)
izmestas = {}

# udaljaem polnye dublikaty strok, odin i tot zhe student ne dolzhen schitatsja dva raza (v etih dannyh ih okazalos 0, no proverit nado)
pirms = len(df)
df = df.drop_duplicates()
izmestas["dublikati"] = pirms - len(df)

# udaljaem semestr 0 i 13, semestra 0 ne byvaet a 13 eto odin vybros, u vseh ostalnyh maksimum 12
pirms = len(df)
df = df[(df["Current_semester"] >= 1) & (df["Current_semester"] <= 12)]
izmestas["semestris nav 1-12"] = pirms - len(df)

# udaljaem tex u kogo rashody na zhizn menshe 1000 taka v mesjac (est dazhe 0 i 6), mediana okolo 9500 tak chto eto javno oshibki vvoda
pirms = len(df)
df = df[df["Cost_without_study"] >= 1000]
izmestas["izdevumi < 1000"] = pirms - len(df)

# udaljaem protivorechie: v Relationship_status napisano Single a v Marital_status Married, odnovremenno eto byt ne mozhet i neponjatno kakoj otvet pravilnyj
pirms = len(df)
df = df[~((df["Relationship_status"] == "Single") & (df["Marital_status"] == "Married"))]
izmestas["Single + Married"] = pirms - len(df)

# perevodim Yes/No v 1/0 v kolonkah friend_circle i Depression, potomu chto tam tekst a model umeet rabotat tolko s chislami
for kolonna in ["friend_circle", "Depression"]:
    df[kolonna] = df[kolonna].map({"Yes": 1, "No": 0})

# sohranjaem v novyj fajl bez indeksa, originalnyj fajl v dati/ ne menjaem
df.to_csv(REZULTATS, index=False)

print("Rindas sakuma:", sakuma)
for iemesls, skaits in izmestas.items():
    print(f"  izmestas ({iemesls}): {skaits}")
print("Rindas beigas:", len(df))
print("Saglabats:", REZULTATS)
