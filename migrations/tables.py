# - form
#     - 1-partner
#     - n-departments
def create_form_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS form (
            id INTEGER PRIMARY KEY AUTOINCREMENT
        )
    """)


# - partner
#     - entity_name
#     - short_name
#     - pic_code
def create_partner_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS partner (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entity_name TEXT NOT NULL,
            short_name TEXT,
            pic_code TEXT 
        )
    """)

# - departments
#     - street
#     - town
#     - post-codes
#     - country
def create_departments_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            partner_id INTEGER NOT NULL,
            street TEXT,
            town TEXT,
            post_code TEXT,
            country TEXT,
            FOREIGN KEY (partner_id) REFERENCES partner(id)
        )
    """)