import pandas as pd

AVOTS = "dati/Student_Depression_Dataset.csv"
REZULTATS = "tirs.csv"

# nolasām ar utf-8-sig, jo faila sākumā ir neredzams BOM simbols un bez tā pirmā kolonna saucas "﻿Gender", nevis "Gender"
df = pd.read_csv(AVOTS, encoding="utf-8-sig")
sakuma = len(df)
izmestas = {}

# izmetam pilnus rindu dublikātus, lai viens un tas pats students netiktu skaitīts divreiz (šajos datos to bija 0, bet pārbaudīt vajag)
pirms = len(df)
df = df.drop_duplicates()
izmestas["dublikati"] = pirms - len(df)

# izmetam 0. un 13. semestri, jo 0. semestra nav, bet 13 ir viens izlecējs, pārējiem maksimums ir 12
pirms = len(df)
df = df[(df["Current_semester"] >= 1) & (df["Current_semester"] <= 12)]
izmestas["semestris nav 1-12"] = pirms - len(df)

# izmetam tos, kam dzīves izdevumi ir mazāki par 1000 taka mēnesī (ir pat 0 un 6), mediāna ir ap 9500, tāpēc tās noteikti ir ievades kļūdas
pirms = len(df)
df = df[df["Cost_without_study"] >= 1000]
izmestas["izdevumi < 1000"] = pirms - len(df)

# izmetam pretrunu: Relationship_status ir Single, bet Marital_status ir Married, tas nevar būt vienlaicīgi un nav skaidrs, kura atbilde ir pareiza
pirms = len(df)
df = df[~((df["Relationship_status"] == "Single") & (df["Marital_status"] == "Married"))]
izmestas["Single + Married"] = pirms - len(df)

# pārvēršam Yes/No par 1/0 kolonnās friend_circle un Depression, jo tur ir teksts, bet modelis strādā tikai ar skaitļiem
for kolonna in ["friend_circle", "Depression"]:
    df[kolonna] = df[kolonna].map({"Yes": 1, "No": 0})

# saglabājam jaunā failā bez indeksa, oriģinālo failu mapē dati/ nemainām
df.to_csv(REZULTATS, index=False)

print("Rindas sakuma:", sakuma)
for iemesls, skaits in izmestas.items():
    print(f"  izmestas ({iemesls}): {skaits}")
print("Rindas beigas:", len(df))
print("Saglabats:", REZULTATS)
