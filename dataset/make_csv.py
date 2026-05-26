import pandas as pd
import os

COLUMNS = [
    "age", "workclass", "fnlwgt", "education", "education-num",
    "marital-status", "occupation", "relationship", "race", "sex",
    "capital-gain", "capital-loss", "hours-per-week", "native-country", "income"
]

base = os.path.dirname(os.path.abspath(__file__))

df_train = pd.read_csv(os.path.join(base, "adult.data"), header=None, names=COLUMNS,
                       sep=r",\s*", engine="python", na_values="?")
df_test  = pd.read_csv(os.path.join(base, "adult.test"), header=None, names=COLUMNS,
                       sep=r",\s*", engine="python", na_values="?", skiprows=1)

df_test["income"] = df_test["income"].str.replace(".", "", regex=False)
df_train["_split"] = "train"
df_test["_split"]  = "test"

df = pd.concat([df_train, df_test], ignore_index=True)
df.to_csv(os.path.join(base, "adult.csv"), index=False)
print(f"adult.csv guardado: {len(df):,} filas, {df.shape[1]} columnas")
print(f"Train: {(df['_split']=='train').sum():,} | Test: {(df['_split']=='test').sum():,}")
print(f"Valores nulos: {df.isnull().sum()[df.isnull().sum()>0].to_dict()}")
