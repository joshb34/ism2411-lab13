# A Boolean filter checks whether each row meets a condition and keeps only the rows where the condition is true
#  df["revenue"] returns a series, df[["revenue"]] returns a dataframe
# the biggest reason is repeatabillity i can write the cleaning and filtering steps once, then run them on new data sets without having to do the work again

import pandas as pd

df = pd.read_csv("/Users/joshberlow/Downloads/retail_sales (1).csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#filter by region
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

#top 5 revenue

print(df.sort_values('revenue', ascending=False).head(5))

#two conditions
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())


#A new column
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

#unique values
print(df['region'].unique())
print(df['region'].value_counts())

#seleect columns
selected = df[['region', 'product', 'revenue']]
print(selected.shape)

#Save
df.to_csv('data/explored.csv', index=False)
