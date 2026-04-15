import pymysql as pyms

class SchoolMgs:
    def __init__(self):
        self.my_con = pyms.connect(
            host="127.0.0.1",
            user="root",
            password="Raphaelkay1??",
        
        )
        self.mycursor = self.my_con.cursor()
        print("Connected successfully")

    def create_database(self):

        self.mycursor.execute("CREATE DATABASE IF NOT EXISTS studentDatabase")
        print("Database created successfully!")
        
    def add_database(self):
        self.mycursor.execute("USE studentDatabase")
        print("database added successfully")

    def show_databases(self):
        self.mycursor.execute("SHOW DATABASES")
        print("Databases:")
        for db in self.mycursor:
            print(db)

    def create_table(self):
        self.mycursor.execute("""
        CREATE TABLE IF NOT EXISTS student_info(
            std_id INT AUTO_INCREMENT PRIMARY KEY,
            full_name VARCHAR(25),
            email VARCHAR(50),
            gender VARCHAR(6),
            level VARCHAR(5),
            phone_num VARCHAR(11) UNIQUE
        )
        """)
        print("Table created successfully")

    def show_columns(self):
        self.mycursor.execute("SHOW COLUMNS FROM student_info")
        print("Columns in student_info:")
        for col in self.mycursor:
            print(col)

    def alter_table(self, query):
        self.mycursor.execute(query)
        self.my_con.commit()
        print("Table altered successfully!")

    def close(self):
        self.mycursor.close()
        self.my_con.close()
        print("Connection closed.")


if __name__ == "__main__":
    db = SchoolMgs()
    try:
        db.create_database()
    except:
        print("database already exists")

    db.add_database()

    db.show_databases()

    try:
        db.create_table()
    except:
        print("table already exists")
        
    db.show_columns()
    # db.alter_table("ALTER TABLE student_info MODIFY full_name VARCHAR(25) AFTER email")
    db.close()




        
    
        
