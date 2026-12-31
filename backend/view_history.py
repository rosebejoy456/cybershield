
from database import get_db_connection

connection = get_db_connection()

cursor = connection.cursor()

cursor.execute("SELECT * FROM scan_history")

records = cursor.fetchall()

for record in records:
    print(dict(record))

connection.close()
