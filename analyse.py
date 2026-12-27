from pathlib import Path
import pandas as pd

# Chemin du CSV, situé dans le même dossier que le script
chemin = Path(__file__).parent / "penguins.csv"
df = pd.read_csv(chemin)

print("=== Aperçu ===")
print(df.head())

print("\n=== Informations ===")
df.info()

print("\n=== Valeurs manquantes ===")
print(df.isna().sum())
# Nettoyage des données
mesures = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
df = df.dropna(subset=mesures)
df["sex"] = df["sex"].fillna("inconnu")

print("\n=== Après nettoyage ===")
print(df.shape)
print(df.isna().sum())
# Question 1 : quelle espèce est la plus lourde en moyenne ?
poids = df.groupby("species")["body_mass_g"].mean()
poids = poids.sort_values(ascending=False).round(0)

print("\n=== Question 1 : poids moyen par espèce (g) ===")
print(poids)
# Question 2 : combien de manchots de chaque espèce par île ?
repartition = df.groupby(["island", "species"]).size().unstack(fill_value=0)

print("\n=== Question 2 : nombre de manchots par île et espèce ===")
print(repartition)
# Question 3 : les plus longues nageoires au-dessus de 4500 g
lourds = df[df["body_mass_g"] > 4500]
top5 = lourds.sort_values("flipper_length_mm", ascending=False).head(5)

print("\n=== Question 3 : top 5 des nageoires (plus de 4500 g) ===")
print(top5[["species", "island", "body_mass_g", "flipper_length_mm"]])
