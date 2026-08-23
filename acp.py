import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("titanic.csv", sep="\t")

df.columns = df.columns.str.strip()

df = df.dropna()

plt.figure(figsize=(6,4))
sns.countplot(x="Survived", data=df)
plt.title("Survived vs Dead")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Survived", data=df[df["Sex"]=="male"])
plt.title("Survived vs Number of Males")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Survived", data=df[df["Sex"]=="female"])
plt.title("Survived vs Number of Females")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="Survived", hue="Pclass", data=df)
plt.title("Survived vs Class")
plt.show()