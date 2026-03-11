# %%
import pandas as pd

# %%
import matplotlib.pyplot as plt

# %%
import seaborn as sns

# %%
df = pd.read_csv("/Users/yerousarra/Desktop/Mon-projet/Perfumes_dataset.csv")

# %%
df.head()

# %%
df.tail()

# %%
df.info()

# %%
df.shape

# %%
print(df.describe())

# %%
print(df.isnull().sum())

# %%
valeur_unique = df.nunique()
print(valeur_unique)

# %%
print(df["target_audience"].value_counts())

# %%
df["target_audience"] = df["target_audience"].replace({
    'Men' : 'Male',
    'Women' : 'Female'
})

# %%
print(df['target_audience'].value_counts())

# %%
print(df[df['target_audience'] == 'Target Audience'][['brand', 'perfume', 'type', 'category', 'longevity']])

# %%
df = df[df['target_audience'] != 'Target Audience']

# %%
print(df['target_audience'].value_counts())

# %%
print(df[df['target_audience'] == 'Gourmand'][['brand', 'perfume', 'type', 'category', 'longevity']])

# %%
df.iloc[203]

# %%
df["target_audience"] = df["target_audience"].replace({
    'Gourmand' : 'Unisex'
})

# %%
print(df['target_audience'].value_counts())

# %%
print(df['longevity'].value_counts())

# %%
df['longevity'] = df['longevity'].replace({
    'Strong :contentReference[oaicite:2]{index=2}' : 'Strong',
    'Light–Medium :contentReference[oaicite:3]{index=3}' : 'Medium',
    'Strong :contentReference[oaicite:4]{index=4}' : 'Strong',
    'Medium :contentReference[oaicite:5]{index=5}' : 'Medium',
    'Medium–Strong :contentReference[oaicite:0]{index=0}' : 'Medium',
    'Medium :contentReference[oaicite:1]{index=1}' : 'Medium',
    'Light–Medium' : 'Medium',
    '6–8 hours' : 'Strong'
})

# %%
print(df['longevity'].value_counts())

# %%
print(df['type'].value_counts())

# %%
df['type'] = df['type'].replace({
    'edp' : 'EDP',
    'edt' : 'EDT',
    'Extrait de Parfum' : 'Parfum',
    'parfum' : 'Parfum',
    'Extrait' : 'Parfum',
    'Attar' : 'Concentrate'
})

# %%
print(df['type'].value_counts())

# %%
print(df.duplicated().sum())

# %%
df = df.drop_duplicates()

# %%
print(df.dtypes)

# %%
# Supprimer les espaces inutiles au début et à la fin des valeurs texte dans tout le DataFrame
df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)

# %%
# Tout mettre en minuscule
df['category'] = df['category'].str.lower()

# %%
# 10 marques les plus représentées
top10_brands = df['brand'].value_counts().head(10)

# Graphique en barres
top10_brands.plot(kind='bar', color='purple', figsize=(10, 5))

# Titres et labels
plt.title('Top 10 des marques les plus représentées')
plt.xlabel('Marque')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %%
# Répartition de target_audience
R_target_audience = df['target_audience'].value_counts()

# Graphique en barres
R_target_audience.plot(kind='pie', autopct='%1.1f%%', figsize=(6, 6))

plt.title('Répartition par audience cible')
plt.ylabel('')  # Supprime le label y inutile

plt.show()



# %%
R_longevity = df['longevity'].value_counts()

# Graphique en barres
R_longevity.plot(kind='bar', color='purple', figsize=(10, 5))

# Titres et labels
plt.title('Répartition de la longévité')
plt.xlabel('Longévité')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %%
R_type_parfums = df['type'].value_counts()

# Graphique en barres
R_type_parfums.plot(kind='bar', color='purple', figsize=(10, 5))

# Titres et labels
plt.title('Répartition des types de parfum')
plt.xlabel('Types de parfums')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %%
Cat_populaires = df['category'].value_counts().head(10)

# Graphique en barres
Cat_populaires.plot(kind='bar', color='purple', figsize=(10, 5))

# Titres et labels
plt.title('Top 10 des catégories de parfum')
plt.xlabel('Catégories de parfum')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %%
df = df[df['category'] != 'unknown']

# %%
Cat_populaires = df['category'].value_counts().head(10)

# Graphique en barres
Cat_populaires.plot(kind='bar', color='purple', figsize=(10, 5))

# Titres et labels
plt.title('Top 10 des catégories de parfum')
plt.xlabel('Catégories de parfum')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %%
# Croiser longevity et target_audience
crosstab = pd.crosstab(df['target_audience'], df['longevity'])

# Graphique groupé
crosstab.plot(kind='bar', figsize=(10, 5))

# Titres et labels
plt.title('Répartition de la longévité selon le public cible')
plt.xlabel('Public cible')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)
plt.legend(title='Longévité')

plt.tight_layout()
plt.show()

# %%
top5_cat = df['category'].value_counts().head(5).index

df_top5 = df[df['category'].isin(top5_cat)]

# Croiser category et target_audience
crosstab = pd.crosstab(df_top5['target_audience'], df_top5['category'])

# Graphique groupé
crosstab.plot(kind='bar', figsize=(10, 5))

# Titres et labels
plt.title('Répartition des catégories selon le public cible')
plt.xlabel('Public cible')
plt.ylabel('Nombre de parfums')
plt.xticks(rotation=45)
plt.legend(title='Catégories')

plt.tight_layout()
plt.show()

# %%



