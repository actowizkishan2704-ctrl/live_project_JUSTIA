import mysql.connector


class JustiaDB:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="actowiz",
            database="justia_db"
        )

        self.cur = self.conn.cursor()

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS lawyer_urls (
            id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
            lawyer_url VARCHAR(500)
        )
        """)
        self.conn.commit()

    def insert_urls(self, urls):
        query = """
        INSERT IGNORE INTO lawyer_urls (lawyer_url)
        VALUES (%s)
        """

        values = [(url,) for url in urls]

        self.cur.executemany(query, values)
        self.conn.commit()

    def close(self):
        self.cur.close()
        self.conn.close()