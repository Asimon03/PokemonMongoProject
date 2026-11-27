# PokemonMongoProject
Dataset and Database for Pokemon cards

Setup:
python -m venv venv
venv\Scripts\activate

pip install datasets pymongo


**Files**:

**import_pokemon.py** -> Imports both datasets and pymongo. Both are needed for loading the dataset and Mongo.

**requirements.txt** -> all of the required installations for the project.

**test_connection.py** -> Testing connection between Python and MongoDB Atlas

**load_dataset.py** -> Loading the Pokémon Card Hugging Face Dataset

**import_to_mongodb.py** -> Script for importing Pokémon Cards into MongoDB Atlas

**query_cards.py** -> Card query for Pokémon cards
