import pandas as pd

# Load CSVs
fake = pd.read_csv("../data/Fake.csv")
true = pd.read_csv("../data/True.csv")

# Add labels
fake["label"] = 1
true["label"] = 0

# Combine
df = pd.concat([fake, true], ignore_index=True)

# Save final dataset
df.to_csv("../data/news.csv", index=False)

print("✅ Dataset saved as ../data/news.csv")
print("Rows:", len(df))
