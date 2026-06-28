import pandas as pd

df = pd.read_csv(r"Nancy_ML_Internship_2026\week4\Loan prediction.csv")

print("First 10 Records:")
print(df.head(10))

print("\nAll Features:")
print(df.columns.tolist())

target = "Loan_Status"
print("\nTarget Variable:", target)

print("\nDataset Shape:", df.shape)

rows, columns = df.shape
print("Number of Records:", rows)
print("Number of Attributes:", columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())





from sklearn.preprocessing import LabelEncoder
# Fill missing values
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
df['Married'] = df['Married'].fillna(df['Married'].mode()[0])
df['Dependents'] = df['Dependents'].fillna(df['Dependents'].mode()[0])
df['Self_Employed'] = df['Self_Employed'].fillna(df['Self_Employed'].mode()[0])
df['Credit_History'] = df['Credit_History'].fillna(df['Credit_History'].mode()[0])

df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].median())
df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].median())

# Convert categorical variables to numerical
le = LabelEncoder()

categorical_cols = [
    'Gender',
    'Married',
    'Dependents',
    'Education',
    'Self_Employed',
    'Property_Area',
    'Loan_Status'
]

for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

# Remove ID column
df.drop('Loan_ID', axis=1, inplace=True)

# Create feature matrix and target variable
X = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

print("Feature Matrix Shape:", X.shape)
print("Target Shape:", y.shape)




import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x='Loan_Status', data=df)
plt.title('Loan Approval Distribution')
plt.show()

sns.boxplot(x='Loan_Status', y='ApplicantIncome', data=df)
plt.title('Applicant Income vs Loan Approval')
plt.show()

sns.countplot(x='Credit_History', hue='Loan_Status', data=df)
plt.title('Credit History vs Loan Approval')
plt.show()


sns.countplot(x='Education', hue='Loan_Status', data=df)
plt.title('Education Level vs Loan Approval')
plt.show()


sns.countplot(x='Property_Area', hue='Loan_Status', data=df)
plt.title('Property Area vs Loan Approval')
plt.show()





from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)

y_pred_lr = lr.predict(X_test)

print("Logistic Regression")
print("Accuracy:", accuracy_score(y_test, y_pred_lr))
print("Precision:", precision_score(y_test, y_pred_lr))
print("Recall:", recall_score(y_test, y_pred_lr))
print("F1 Score:", f1_score(y_test, y_pred_lr))


dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_train, y_train)

y_pred_dt = dt.predict(X_test)

print("\nDecision Tree")
print("Accuracy:", accuracy_score(y_test, y_pred_dt))
print("Precision:", precision_score(y_test, y_pred_dt))
print("Recall:", recall_score(y_test, y_pred_dt))
print("F1 Score:", f1_score(y_test, y_pred_dt))


rf = RandomForestClassifier(random_state=42)
rf.fit(X_train, y_train)

y_pred_rf = rf.predict(X_test)

print("\nRandom Forest")
print("Accuracy:", accuracy_score(y_test, y_pred_rf))
print("Precision:", precision_score(y_test, y_pred_rf))
print("Recall:", recall_score(y_test, y_pred_rf))
print("F1 Score:", f1_score(y_test, y_pred_rf))


results = {
    'Model': ['Logistic Regression', 'Decision Tree', 'Random Forest'],
    'Accuracy': [
        accuracy_score(y_test, y_pred_lr),
        accuracy_score(y_test, y_pred_dt),
        accuracy_score(y_test, y_pred_rf)
    ],
    'Precision': [
        precision_score(y_test, y_pred_lr),
        precision_score(y_test, y_pred_dt),
        precision_score(y_test, y_pred_rf)
    ],
    'Recall': [
        recall_score(y_test, y_pred_lr),
        recall_score(y_test, y_pred_dt),
        recall_score(y_test, y_pred_rf)
    ],
    'F1 Score': [
        f1_score(y_test, y_pred_lr),
        f1_score(y_test, y_pred_dt),
        f1_score(y_test, y_pred_rf)
    ]
}

comparison_df = pd.DataFrame(results)
print(comparison_df)





from sklearn.model_selection import StratifiedKFold, cross_val_score
import numpy as np

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

lr_scores = cross_val_score(lr, X, y, cv=skf, scoring='accuracy')

print("Logistic Regression")
print("Fold Accuracies:", lr_scores)
print("Mean Accuracy:", np.mean(lr_scores))
print("Standard Deviation:", np.std(lr_scores))

dt_scores = cross_val_score(dt, X, y, cv=skf, scoring='accuracy')

print("\nDecision Tree")
print("Fold Accuracies:", dt_scores)
print("Mean Accuracy:", np.mean(dt_scores))
print("Standard Deviation:", np.std(dt_scores))

rf_scores = cross_val_score(rf, X, y, cv=skf, scoring='accuracy')

print("\nRandom Forest")
print("Fold Accuracies:", rf_scores)
print("Mean Accuracy:", np.mean(rf_scores))
print("Standard Deviation:", np.std(rf_scores))





from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    estimator=RandomForestClassifier(random_state=42),
    param_grid=param_grid,
    cv=5,
    scoring='accuracy'
)

grid_search.fit(X_train, y_train)


print("Best Parameters:", grid_search.best_params_)
print("Best Cross Validation Score:", grid_search.best_score_)

best_rf = grid_search.best_estimator_

y_pred_tuned = best_rf.predict(X_test)

print("Test Accuracy:", accuracy_score(y_test, y_pred_tuned))
print("Precision:", precision_score(y_test, y_pred_tuned))
print("Recall:", recall_score(y_test, y_pred_tuned))
print("F1 Score:", f1_score(y_test, y_pred_tuned))

best_rf = grid_search.best_estimator_

y_pred_tuned = best_rf.predict(X_test)

print("Test Accuracy:", accuracy_score(y_test, y_pred_tuned))
print("Precision:", precision_score(y_test, y_pred_tuned))
print("Recall:", recall_score(y_test, y_pred_tuned))
print("F1 Score:", f1_score(y_test, y_pred_tuned))


dt2 = DecisionTreeClassifier(max_depth=2, random_state=42)
dt2.fit(X_train, y_train)

train_acc2 = dt2.score(X_train, y_train)
test_acc2 = dt2.score(X_test, y_test)


dt5 = DecisionTreeClassifier(max_depth=5, random_state=42)
dt5.fit(X_train, y_train)

train_acc5 = dt5.score(X_train, y_train)
test_acc5 = dt5.score(X_test, y_test)


dt15 = DecisionTreeClassifier(max_depth=15, random_state=42)
dt15.fit(X_train, y_train)

train_acc15 = dt15.score(X_train, y_train)
test_acc15 = dt15.score(X_test, y_test)


import pandas as pd

bias_variance = pd.DataFrame({
    'Max Depth': [2, 5, 15],
    'Training Accuracy': [train_acc2, train_acc5, train_acc15],
    'Testing Accuracy': [test_acc2, test_acc5, test_acc15]
})

print(bias_variance)