from src.load_data import load_students
from src.indexes import build_range_index, build_hash_index

class IndexManager:
    def __init__(self):
        data = load_students()
        self.range_index = build_range_index(data)
        self.hash_index = build_hash_index(data)
