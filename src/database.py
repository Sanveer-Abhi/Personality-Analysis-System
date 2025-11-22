import mysql.connector 


class Database:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Abhi!!!!1",
            database="personality_system"
        )
        self.cur = self.conn.cursor()

    def save_user(self, user, scores):
        self.cur.execute("INSERT INTO users (name, age) VALUES (%s, %s)",
                         (user.name, user.age))
        user_id = self.cur.lastrowid

        for trait, score in scores.items():
            self.cur.execute(
                "INSERT INTO scores (user_id, trait, score) VALUES (%s, %s, %s)",
                (user_id, trait, score)
            )

        self.conn.commit()
        return user_id
