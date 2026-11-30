from datasets import load_dataset

# download from hugging face 
ds = load_dataset("felixludos/babel-briefings")
print(ds)

# initial cleaning 
train_ds = ds["train"]
cols_to_keep = ['ID','publishedAt', 'instances', 'source-name', 'en-title', 'title']
subset = train_ds.select_columns(cols_to_keep)
print(subset[0])

# break into chunks for upload to github
split_size = 700000 
for i in range(0, len(subset), split_size):
    print(f"Processing chunk {i//split_size}...")
    chunk = subset.select(range(i, min(i + split_size, len(subset))))
    chunk.to_parquet(f"data/raw/original_data_{i//split_size}.parquet")
    print(f"Finished and saved chunk {i//split_size}!")


print("Done")