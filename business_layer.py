# business_layer.py

import psycopg2


class In450Business:

    def __init__(self, server: str, database: str, user: str, password: str):
        self.server = server
        self.database = database
        self.user = user
        self.password = password

        conn_string = f"host={server} dbname={database} user={user} password={password}"
        self.conn = psycopg2.connect(conn_string)

    def get_in450a_row_count(self) -> int:
        with self.conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM in450a;")
            count = cur.fetchone()[0]
        return count

    def get_in450c_row_count(self) -> int:
        with self.conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM in450c;")
            count = cur.fetchone()[0]
        return count

    def get_in450b_names(self):
        with self.conn.cursor() as cur:
            cur.execute("SELECT first_name, last_name FROM in450b;")
            rows = cur.fetchall()
        return rows

    def get_in450a_all(self):
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM in450a;")
            rows = cur.fetchall()
        return rows

    def get_in450b_all(self):
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM in450b;")
            rows = cur.fetchall()
        return rows

    def get_in450c_all(self):
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM in450c;")
            rows = cur.fetchall()
        return rows

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None