from bisect import bisect_left, bisect_right
from src.db_connect import get_connection
from src.index_manager import IndexManager
from src.persist_index import load_index
import time

index_mgr = IndexManager()
school_trie = load_index("school_trie.idx")


def range_query(range_index, low, high):
    left = bisect_left(range_index, (low, -1))
    right = bisect_right(range_index, (high, float('inf')))
    return [sid for _, sid in range_index[left:right]]


def fetch_students(student_ids):
    if not student_ids:
        return []

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    ids_str = ",".join(map(str, student_ids))
    query = f"SELECT * FROM students WHERE student_id IN ({ids_str})"

    cursor.execute(query)
    result = cursor.fetchall()

    conn.close()
    return result


def optimized_query_with_trie(score_low, score_high, internet_status, school_prefix):
    score_ids = set(range_query(index_mgr.range_index, score_low, score_high))
    internet_ids = set(index_mgr.hash_index.get(internet_status, []))
    school_ids = set(school_trie.prefix_search(school_prefix))

    final_ids = score_ids & internet_ids & school_ids
    return fetch_students(list(final_ids))


if __name__ == "__main__":
    start = time.time()

    results = optimized_query_with_trie(10, 15, "yes", "GP")

    end = time.time()

    print("Trie-optimized result count:", len(results))
    print("Optimized query time:", round(end - start, 6), "seconds")

