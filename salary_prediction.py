import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("hr_salary_data.csv")

# Encode categorical variables
df_encoded = df.copy()
label_encoders = {}

for col in ["Gender", "Department", "EducationLevel", "JobRole", "City"]:
    le = LabelEncoder()
    df_encoded[col] = le.fit_transform(df_encoded[col])
    label_encoders[col] = le

# Define features and target
X = df_encoded.drop(["EmployeeID", "Name", "Salary"], axis=1)
y = df_encoded["Salary"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Random Forest Regression
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)
rf_mse = mean_squared_error(y_test, rf_predictions)
rf_r2 = r2_score(y_test, rf_predictions)

print(f"Random Forest MSE: {rf_mse:.2f}")
print(f"Random Forest R² Score: {rf_r2:.2f}")

# Predict salary for one test sample using Random Forest
sample_input = X_test.iloc[0:1]
rf_predicted_salary = rf_model.predict(sample_input)[0]
print(f"Random Forest predicted salary: {rf_predicted_salary:.2f}")

# Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)
lr_mse = mean_squared_error(y_test, lr_predictions)
lr_r2 = r2_score(y_test, lr_predictions)

print(f"Linear Regression MSE: {lr_mse:.2f}")
print(f"Linear Regression R² Score: {lr_r2:.2f}")

# Predict salary for the same test sample using Linear Regression
lr_predicted_salary = lr_model.predict(sample_input)[0]
print(f"Linear Regression predicted salary: {lr_predicted_salary:.2f}")
