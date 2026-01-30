import pickle

def save_index(index, filename):
    with open(filename, "wb") as f:
        pickle.dump(index, f)

def load_index(filename):
    with open(filename, "rb") as f:
        return pickle.load(f)
