import pandas as pd

# Charger le dataset
df = pd.read_csv("absenteeism_data.csv")

# Afficher les premières lignes
print("Aperçu des données :")
print(df.head())

print("\nInformations générales :")
print(df.info())

print("\nStatistiques descriptives :")
print(df.describe())
import matplotlib.pyplot as plt
import seaborn as sns

# Histogramme des jours d'absence
plt.figure(figsize=(8,5))
sns.histplot(df['Sick_Days'], bins=10, kde=True, color='skyblue')
plt.title("Distribution des jours d'absence")
plt.xlabel("Sick Days")
plt.ylabel("Nombre d'employés")
plt.savefig("histogram_sick_days.png")
plt.show()


#salaire moyen payé par département
plt.figure(figsize=(8,5))
sns.barplot(x='Department', y='Monthly_Salary', data=df, ci=None, palette='viridis')
plt.title("Salaire moyen par département")
plt.ylabel("Salaire mensuel")
plt.savefig("salary_by_department.png")
plt.show()


#Relaton âge et jour d'absence 
plt.figure(figsize=(8,5))
sns.scatterplot(x='Age', y='Sick_Days', data=df, hue='Department', s=100)
plt.title("Relation âge vs jours d'absence")
plt.savefig("age_vs_sickdays.png")
plt.show()



import matplotlib.pyplot as plt
import seaborn as sns


summary = df.groupby('Department')[['Sick_Days', 'Monthly_Salary']].mean().reset_index()
summary.to_csv("summary_by_department.csv", index=False)
print(summary)

df = pd.read_csv(r"C:\Users\ADMIN\Desktop\absenteeism_project\absenteeism_data.csv")
