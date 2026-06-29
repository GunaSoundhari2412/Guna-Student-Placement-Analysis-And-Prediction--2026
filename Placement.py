# ============================
# Student Placement Analysis & Prediction
# ============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("placement.csv")

# ----------------------------
# Create Folder for Graphs
# ----------------------------
os.makedirs("graphs", exist_ok=True)

# ----------------------------
# Dataset Overview
# ----------------------------
print("First 5 Rows")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistical Summary")
print(df.describe())

sns.set_style("whitegrid")

# ====================================================
# 1. CGPA vs Placement
# ====================================================

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="PlacementStatus", y="CGPA")
plt.title("CGPA vs Placement")
plt.xlabel("Placement Status")
plt.ylabel("CGPA")
plt.tight_layout()

plt.savefig("graphs/CGPA_vs_Placement.png", dpi=300)
plt.show()
plt.close()

# ====================================================
# 2. Internships vs Placement
# ====================================================

plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Internships", hue="PlacementStatus")
plt.title("Internships vs Placement")
plt.xlabel("Number of Internships")
plt.ylabel("Student Count")
plt.tight_layout()

plt.savefig("graphs/Internships_vs_Placement.png", dpi=300)
plt.show()
plt.close()

# ====================================================
# 3. Projects vs Placement
# ====================================================

plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Projects", hue="PlacementStatus")
plt.title("Projects vs Placement")
plt.xlabel("Number of Projects")
plt.ylabel("Student Count")
plt.tight_layout()

plt.savefig("graphs/Projects_vs_Placement.png", dpi=300)
plt.show()
plt.close()

# ====================================================
# 4. Soft Skills vs Placement
# ====================================================

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="PlacementStatus", y="SoftSkillsRating")
plt.title("Soft Skills vs Placement")
plt.xlabel("Placement Status")
plt.ylabel("Soft Skills Rating")
plt.tight_layout()

plt.savefig("graphs/SoftSkills_vs_Placement.png", dpi=300)
plt.show()
plt.close()

# ====================================================
# 5. Aptitude Score vs Placement
# ====================================================

plt.figure(figsize=(8,5))
sns.boxplot(data=df, x="PlacementStatus", y="AptitudeTestScore")
plt.title("Aptitude Score vs Placement")
plt.xlabel("Placement Status")
plt.ylabel("Aptitude Test Score")
plt.tight_layout()

plt.savefig("graphs/Aptitude_vs_Placement.png", dpi=300)
plt.show()
plt.close()

print("\n✅ All graphs are saved successfully inside the 'graphs' folder.")
