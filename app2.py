import psycopg2



conn = psycopg2.connect(
    database="refrigerator_online",
    user="postgres",
    password="dihshfeyfqwyg$XDLBJ901",
    host="localhost",
    port="5432"
    )
print(f"Кодировка соединения: {conn.encoding}")
cur = conn.cursor()

name = 'rer'

cur.execute("SELECT * FROM refrigerators WHERE name_refrigerator = %s",
        (name,)
    )
print(cur.fetchall())


