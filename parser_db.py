import mysql.connector
import json


class JustiaDB:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="actowiz",
            database="justia_db"
        )

        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS lawyer_details (
            id INT AUTO_INCREMENT PRIMARY KEY,
            contact_name TEXT,
            contact_phone_number TEXT,
            contact_role TEXT,
            source TEXT,
            contact_practice_areas TEXT,
            contact_source_link TEXT
        )
        """)

        self.conn.commit()


    def insert_lawyer(self, data):

        query = """
        INSERT IGNORE INTO lawyer_details
        (
            contact_name,
            contact_phone_number,
            contact_role,
            source,
            contact_practice_areas,
            contact_source_link
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """

        values = (
            data.get("contact_name"),
            data.get("contact_phone_number"),
            data.get("contact_role"),
            data.get("source"),
            data.get("contact_practice_areas"),
            data.get("contact_source_link")
        )

        self.cursor.execute(query, values)
        self.conn.commit()


    def close(self):
        self.cursor.close()
        self.conn.close()