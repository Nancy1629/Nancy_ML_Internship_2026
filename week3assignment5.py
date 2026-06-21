import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv("Nancy_ML_Internship_2026/Week3/agriculture_yield_dataset.csv")

print("Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nFirst 10 Records:")
print(df.head(10))

#Q2
import pandas as pd

df = pd.read_csv("Nancy_ML_Internship_2026/Week3/agriculture_yield_dataset.csv")

print("Data Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


# Q3
print("\n\nQ3: Descriptive Statistics")

stats = df.describe()

print(stats)

print("\nFeature with Highest Mean:")
print(stats.loc['mean'].idxmax())

print("\nFeature with Highest Standard Deviation:")
print(stats.loc['std'].idxmax())



# ---------------- Q4 ----------------
print("\n\nQ4: Distribution Analysis")

# Rainfall Histogram
plt.hist(df['rainfall_mm'])
plt.title("Rainfall Distribution")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Frequency")
plt.show()

# Temperature Histogram
plt.hist(df['temperature_c'])
plt.title("Temperature Distribution")
plt.xlabel("Temperature (C)")
plt.ylabel("Frequency")
plt.show()

# Fertilizer Histogram
plt.hist(df['fertilizer_kg'])
plt.title("Fertilizer Distribution")
plt.xlabel("Fertilizer (kg)")
plt.ylabel("Frequency")
plt.show()

# Yield Histogram
plt.hist(df['yield_ton_per_hectare'])
plt.title("Yield Distribution")
plt.xlabel("Yield")
plt.ylabel("Frequency")
plt.show()



# ---------------- Q5 ----------------
print("\n\nQ5: Crop Type Analysis")

print(df['crop_type'].value_counts())

sns.countplot(x='crop_type', data=df)
plt.title("Crop Type Count")
plt.show()

print("\nMost Frequent Crop:")
print(df['crop_type'].value_counts().idxmax())



# ---------------- Q6 ----------------
print("\n\nQ6: Soil Type Analysis")

soil_counts = df['soil_type'].value_counts()

print(soil_counts)

print("\nMost Common Soil Type:")
print(soil_counts.idxmax())

sns.countplot(x='soil_type', data=df)
plt.title("Soil Type Count")
plt.show()


# ---------------- Q8 ----------------
print("\n\nQ8: Scatter Plot Analysis")

# Rainfall vs Yield
plt.scatter(df['rainfall_mm'], df['yield_ton_per_hectare'])
plt.title("Rainfall vs Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (ton/hectare)")
plt.show()

# Fertilizer vs Yield
plt.scatter(df['fertilizer_kg'], df['yield_ton_per_hectare'])
plt.title("Fertilizer vs Yield")
plt.xlabel("Fertilizer (kg)")
plt.ylabel("Yield (ton/hectare)")
plt.show()


# ---------------- Q9 ----------------
print("\n\nQ9: Correlation Analysis")

corr_matrix = df.corr(numeric_only=True)

print(corr_matrix)

sns.heatmap(corr_matrix, annot=True)
plt.title("Correlation Heatmap")
plt.show()

print("\nCorrelation with Yield:")
print(corr_matrix['yield_ton_per_hectare'].sort_values(ascending=False))


# ---------------- Q10 ----------------
print("\n\nQ10: Group-Based Analysis")

crop_avg = df.groupby('crop_type')['yield_ton_per_hectare'].mean()

print("\nAverage Yield by Crop Type:")
print(crop_avg)

soil_avg = df.groupby('soil_type')['yield_ton_per_hectare'].mean()

print("\nAverage Yield by Soil Type:")
print(soil_avg)

print("\nCrop with Highest Average Yield:")
print(crop_avg.idxmax())

print("\nSoil Type with Highest Average Yield:")
print(soil_avg.idxmax())


# ---------------- Q11 ----------------
print("\n\nQ11: Feature Encoding")

# Identify categorical columns
print("Categorical Columns:")
print(df.select_dtypes(include='object').columns)

# One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=['crop_type', 'soil_type'])

print("\nFirst 5 Rows of Encoded Dataset:")
print(df_encoded.head())


# ---------------- Q12 ----------------
print("\n\nQ12: Feature Selection")

# Input features
X = df_encoded.drop('yield_ton_per_hectare', axis=1)

# Target variable
y = df_encoded['yield_ton_per_hectare']

print("Input Features (X):")
print(X.head())

print("\nTarget Variable (y):")
print(y.head())



# ---------------- Q13 ----------------
print("\n\nQ13: Train-Test Split")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

print("X_train Shape:", X_train.shape)
print("X_test Shape:", X_test.shape)
print("y_train Shape:", y_train.shape)
print("y_test Shape:", y_test.shape)


# ---------------- Q14 ----------------
print("\n\nQ14: Linear Regression Model")

model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Coefficients
print("Model Coefficients:")
print(model.coef_)

# Intercept
print("\nModel Intercept:")
print(model.intercept_)

# Feature names with coefficients
coef_df = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
})

print("\nFeature Coefficients:")
print(coef_df)

# Highest positive coefficient
highest_feature = coef_df.loc[coef_df['Coefficient'].idxmax()]

print("\nFeature with Highest Positive Coefficient:")
print(highest_feature)