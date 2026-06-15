import sqlite3

class MemoryDB:

    def __init__(self):

        self.conn = sqlite3.connect("kanchha.db")
        self.cursor = self.conn.cursor()


    def add_fact(self, fact):


        self.cursor.execute(
            """
            INSERT INTO facts(fact)
            VALUES(?)
            """,
            (fact,)
        )

        self.conn.commit()

    def get_facts(self):

        self.cursor.execute(
            "SELECT * FROM facts"
        )

        return self.cursor.fetchall()


    def add_note(self, title, content):

        self.cursor.execute(
            """
            INSERT INTO notes(title, content)
            VALUES(?, ?)
            """,
            (title, content)
        )

        self.conn.commit()

    def get_notes(self):

        self.cursor.execute(
            "SELECT * FROM notes"
        )

        return self.cursor.fetchall()

    def add_task(self, task):

        self.cursor.execute(
            """
            INSERT INTO tasks(task)
            VALUES(?)
            """,
            (task,)
        )

        self.conn.commit()

    def get_tasks(self):

        self.cursor.execute(
            "SELECT * FROM tasks"
        )

        return self.cursor.fetchall()

    def close(self):
        self.conn.close()