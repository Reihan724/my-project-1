import pandas as pd

df = pd.read_csv('data1/bcell_cleaned.csv')

df = df.iloc[1:].copy()

organism_counts = df["Assay Antigen.13"].value_counts()

pd.set_option("display.max_rows", None)
print(organism_counts)
#============================================================

df = df.iloc[1:].copy()

human_epitopes = df[df["Assay Antigen.13"] == "Homo sapiens"]

human_epitope_counts = human_epitopes["Assay Antigen.7"].value_counts()
print(human_epitope_counts)

#============================================================