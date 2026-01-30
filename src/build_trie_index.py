from src.trie_index import CompressedTrie
from src.db_connect import get_connection
from src.persist_index import save_index

def build_school_trie():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT student_id, school FROM students")
    rows = cursor.fetchall()
    conn.close()

    trie = CompressedTrie()
    for sid, school in rows:
        trie.insert(school, sid)

    return trie

if __name__ == "__main__":
    trie = build_school_trie()
    save_index(trie, "school_trie.idx")
    print("Trie index built and saved to disk")
