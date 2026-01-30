from src.db_connect import get_connection

def load_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(""" SELECT student_id, final_score,internet 
                   FROM students""")
    
    data = cursor.fetchall()
    conn.close()
    return data

if __name__ == "__main__":
    students=load_students()
    print("Records loaded:",len(students))