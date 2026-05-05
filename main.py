# This is a sample Python script.
import sqlite3

from python_form.migrations import tables


# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def connect_create_db():
    conn = sqlite3.connect('form.db')
    return conn

def initialize_db(conn):
    c = conn.cursor()

    tables.create_partner_table(c)
    tables.create_departments_table(c)
    tables.create_form_table(c)

    conn.commit()
    conn.close()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    conn = connect_create_db()
    initialize_db(conn)
