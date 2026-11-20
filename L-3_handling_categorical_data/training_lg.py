
import pandas as pd
import numpy as np

# ============================================================
# STEP 1: LOAD THE DATASET
# ============================================================

df = pd.read_csv('dataset/customer_purchase_prediction.csv')



# ============================================================
# IDENTIFY FEATURE TYPES
# ============================================================


# Numerical features
numerical_columns = [
    'Age',
    'Annual_Income'
]

# Nominal categorical features
nominal_columns = [
    'Gender',
    'City'
]

# Ordinal categorical features

ordinal_columns = [
    'Education',
    'Membership'
]


# ============================================================
# SEPARATE INPUT FEATURES AND TARGET
# ============================================================

# X = Input features
# y = Target variable

X = df.drop(columns=['Purchased'])

y = df['Purchased']

print("\nInput Features:")
print(X.head())

print("\nTarget Variable:")
print(y.head())


from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)



from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import OrdinalEncoder

nominal_encoder = OneHotEncoder(
    handle_unknown='ignore'
)

ordinal_encoder = OrdinalEncoder(
    categories=[
        ['School', 'Graduate', 'Postgraduate', 'PhD'],
        ['Bronze', 'Silver', 'Gold', 'Platinum']
    ]
)


from sklearn.compose import ColumnTransformer

preprocessor = ColumnTransformer(
    transformers=[
        ('nom', nominal_encoder, nominal_columns),
        ('ord', ordinal_encoder, ordinal_columns)
    ],
        remainder='passthrough'
)



X_train_transformed = preprocessor.fit_transform(X_train)

# Transform testing data using the same fitted encoders

X_test_transformed = preprocessor.transform(X_test)


from sklearn.linear_model import LogisticRegression

# Create model

model = LogisticRegression()

# Train model using transformed training data

model.fit(X_train_transformed, y_train)

print("\nModel Training Completed Successfully!")


y_pred = model.predict(X_test_transformed)

print("\nActual Values:")
print(y_test.values)

print("\nPredicted Values:")
print(y_pred)

