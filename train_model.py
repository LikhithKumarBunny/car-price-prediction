import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("car_data.csv")

# ⭐ Clean column names
df.columns = df.columns.str.strip()

print(df.columns)

# Remove Car_Name
if "Car_Name" in df.columns:
    df = df.drop("Car_Name", axis=1)

label_encoders = {}

for col in ["Fuel_Type", "Selling_type", "Transmission"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

X = df.drop("Selling_Price", axis=1)
y = df["Selling_Price"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

prediction = model.predict(X_test)

print("Accuracy:", r2_score(y_test, prediction))

joblib.dump(model, "model.pkl")
joblib.dump(label_encoders, "encoder.pkl")