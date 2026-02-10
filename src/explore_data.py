# %%
import pandas as pd

#Load the raw data
df = pd.read_csv("data/hospitals_raw.csv")

# %%
# What columns do we have?
print("Columns in the dataset:")
for col in df.columns:
    print(f" - {col}")

# %%
# how many hospitals total?
print(f"\nTotal number of hospitals: {len(df)}")

# %%
#Rating column and what is it called?
rating_cols = [col for col in df.columns if 'rating' in col.lower()]
print(f"\nRating columns found: {rating_cols}")

# %%
# Look at the hosipital overall rating
print("\nHospital Rating value counts:")
print(df['hospital_overall_rating'].value_counts())

# %%
# Preview the data
df.head()
