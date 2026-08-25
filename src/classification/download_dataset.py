from datasets import load_dataset

print("Loading PlantVillage dataset...")

dataset = load_dataset(
    "geraldmc/plantvillage-full"
)

print("Dataset loaded successfully!")
print(dataset)

# Save dataset locally
save_path = "data/raw/plantvillage"

print(f"\nSaving dataset to: {save_path}")

dataset.save_to_disk(save_path)

print("\nDataset saved successfully!")