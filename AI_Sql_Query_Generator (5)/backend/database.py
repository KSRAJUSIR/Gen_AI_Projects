# SQLite3 is a Built in python library used to communicate with SQL Databases
import sqlite3
connection = sqlite3.connect("data/company.db") # 
cursor = connection.cursor()

# Create 1st table
cursor.execute(
    """
    CREATE TABLE DEPARTMENTS(
        department_id INTEGER PRIMARY KEY,
        department_name TEXT
    )
    """
)

# creating Employee table
cursor.execute(
    """
    CREATE TABLE EMPLOYEES(
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        department_id INTEGER,
        salary INTEGER
    )
    """
)

# Insert sample data into Department table
cursor.execute(
    """
    INSERT INTO DEPARTMENTS VALUES
    (1, "IT"),
    (2, "HR"),
    (3, "FINANCE")
    """
)

# Inserting sample data into Employees table
cursor.execute(
    """
    INSERT INTO EMPLOYEES 
    VALUES
    (1,"John",30,1,70000),
    (2,"Alice",25,2,50000),
    (3,"David",35,1,90000),
    (4,"Emma",28,3,65000),
    (5,"Michael",40,2,80000)
    """
)

# Save it permanantly
connection.commit()
connection.close()