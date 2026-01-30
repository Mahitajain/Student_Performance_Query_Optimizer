from src.load_data import load_students

def build_range_index(data):
    return sorted([(row[1],row[0])for row in data])
def build_hash_index(data):
    index = {}
    for student_id,_,internet in data:
        index.setdefault(internet,[]).append(student_id)
    return index

if __name__ == "__main__":
    data = load_students()
    range_index = build_range_index(data)
    hash_index = build_hash_index(data)

    print("Range index size:" , len(range_index))
    print("Hash index keys:" , hash_index.keys())