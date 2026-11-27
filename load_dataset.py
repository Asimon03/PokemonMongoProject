from datasets import load_dataset

dataset = load_dataset("TheFusion21/PokemonCards")

for i in range(5):
    print(dataset["train"][i])