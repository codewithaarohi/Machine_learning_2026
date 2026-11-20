import pandas as pd

df = pd.read_csv('dataset/customer_purchase_prediction.csv')

ordinal_columns = [
    'Education',
    'Membership'
]

from sklearn.preprocessing import OrdinalEncoder

ordinal_encoder = OrdinalEncoder(
    categories=[
        ['School', 'Graduate', 'Postgraduate', 'PhD'],
        ['Bronze', 'Silver', 'Gold', 'Platinum']
    ]
)

encoded_data = ordinal_encoder.fit_transform(
    df[ordinal_columns]
)

encoded_df = pd.DataFrame(
    encoded_data,
    columns=ordinal_columns,
    index=df.index
)

print(encoded_df)