import sqlite3

def init_db():
    conn=sqlite3.connect("it_assets.db")
    conn.execute("PRAGMA foreign_keys = ON;") #enable FK constraints
    cursor=conn.cursor()

    cursor.executescript('''
    CREATE TABLE IF NOT EXISTS assets (
        asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
        tag_number TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Available' CHECK(status IN ('Available', 'Borrowed', 'Maintenance'))
    );
    CREATE TABLE IF NOT EXISTS borrowers (
        borrower_id INTEGER PRIMARY KEY AUTOINCREMENT,
        badge_id TEXT UNIQUE NOT NULL,
        full_name TEXT NOT NULL,
        department TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        asset_id INTEGER NOT NULL,
        borrower_id INTEGER NOT NULL,
        borrow_date TEXT NOT NULL,
        due_date TEXT NOT NULL,
        return_date TEXT,
        FOREIGN KEY (asset_id) REFERENCES assets(asset_id),
        FOREIGN KEY (borrower_id) REFERENCES borrowers(borrower_id)
    );
    ''')
    conn.commit()
    conn.close()


def get_conn():
    conn=sqlite3.connect("it_assets.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

if __name__ == "__main__":
    init_db()