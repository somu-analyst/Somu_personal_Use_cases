from ofxparse import OfxParser
import pandas as pd

with open(r'C:\Users\srini\Downloads\20250701.ofx') as file:
    ofx = OfxParser.parse(file)


transactions = ofx.account.statement.transactions


all_attrs = set()
for t in transactions:
    all_attrs.update(vars(t).keys())

data = []
for t in transactions:
    row = {}
    for attr in all_attrs:
        row[attr] = getattr(t, attr, None)
    data.append(row)

df = pd.DataFrame(data)


# Save to CSV file
df.to_csv(r"C:\Users\srini\Downloads\20250701.csv", index=False)

print("CSV file '20250701.csv' created successfully.")