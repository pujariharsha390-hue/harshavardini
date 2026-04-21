import matplotlib.pyplot as plt
import seaborn as sns

print("=== DATA VISUALIZATION (EDA) ===")

# Chart 1: Count of Diabetic vs Non-Diabetic
plt.figure(figsize=(6, 4))
sns.countplot(x='Outcome', data=df, palette='Set2')
plt.title('Diabetic (1) vs Non-Diabetic (0) Count')
plt.xlabel('Outcome')
plt.ylabel('Count')
plt.savefig('chart_outcome_count.png')
plt.show()
print("Chart 1 saved!")

# Chart 2: Correlation Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap='coolwarm')
plt.title('Feature Correlation Heatmap')
plt.savefig('chart_heatmap.png')
plt.show()
print("Chart 2 saved!")

# Chart 3: Distribution of Glucose
plt.figure(figsize=(6, 4))
sns.histplot(df['Glucose'], kde=True, bins=20)
plt.title('Glucose Distribution')
plt.savefig('chart_glucose_distribution.png')
plt.show()
print("Chart 3 saved!")

# Chart 4: BMI vs Outcome
plt.figure(figsize=(6, 4))
sns.boxplot(x='Outcome', y='BMI', data=df)
plt.title('BMI vs Diabetes Outcome')
plt.savefig('chart_bmi_vs_outcome.png')
plt.show()
print("Chart 4 saved!")