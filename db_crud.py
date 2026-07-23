import sqlite3
from init_db import get_conn

def add_asset(tag_number, name, category) :
    try:
        with get_conn() as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO assets (tag_number, name, category) VALUES (?, ?, ?)", (tag_number, name, category))
            conn.commit()
            return True, "Asset added successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Tag number already exists!"

def get_assets() :
    with get_conn() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM assets")
        return cursor.fetchall()

def get_available_assets() :
    with get_conn() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM assets WHERE status = 'Available'")  
        return cursor.fetchall()
    

def update_asset(asset_id, tag_number, name, category, status) :
    try:
        with get_conn() as conn:
            cursor=conn.cursor()
            cursor.execute("UPDATE assets SET tag_number = ?, name = ?, category = ?, status = ? WHERE asset_id = ?", (tag_number, name, category, status, asset_id))
            conn.commit()
            return True, "Asset updated successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Tag number already exists!"
        
def delete_asset(asset_id) :
    try:
        with get_conn() as conn:
            cursor=conn.cursor()
            cursor.execute("DELETE FROM assets WHERE asset_id = ?", (asset_id,))
            conn.commit()
            return True, "Asset deleted successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Cannot delete asset, it is linked to an existing loan record."
    
def get_active_loan_for_asset(asset_id):
    with get_conn() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT loan_id FROM loans WHERE asset_id = ? AND return_date IS NULL", (asset_id,))
        return cursor.fetchone()

def add_borrower(badge_id, full_name, department) :
    try:
        with get_conn() as conn:
            cursor=conn.cursor()
            cursor.execute("INSERT INTO borrowers (badge_id, full_name, department) VALUES (?, ?, ?)", (badge_id, full_name, department))
            conn.commit()
            return True, "Borrower added successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Badge ID already exists!"

def get_borrowers() :
    with get_conn() as conn:
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM borrowers")
        return cursor.fetchall()
    
def update_borrower(borrower_id, badge_id, full_name, department) :
    try:
        with get_conn() as conn:
            cursor=conn.cursor()
            cursor.execute("UPDATE borrowers SET badge_id = ?, full_name = ?, department = ? WHERE borrower_id = ?", (badge_id, full_name, department, borrower_id))
            conn.commit()
            return True, "Borrower updated successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Badge ID already exists!"

def delete_borrower(borrower_id) :
    try:
        with get_conn() as conn:
            cursor=conn.cursor()
            cursor.execute("DELETE FROM borrowers WHERE borrower_id = ?", (borrower_id,))
            conn.commit()
            return True, "Borrower deleted successfully!"
    except sqlite3.IntegrityError:
        return False, "Error: Cannot delete borrower, they are linked to an existing loan record."

def borrow_asset(asset_id, borrower_id, due_date) :
    with get_conn() as conn:
        cursor=conn.cursor()
        
        cursor.execute("SELECT status FROM assets WHERE asset_id = ?", (asset_id,))
        asset=cursor.fetchone()
        if not asset or asset[0] != "Available":
            return False, "Error: Asset is not available for borrowing!"
        
        cursor.execute("INSERT INTO loans (asset_id, borrower_id, borrow_date, due_date) VALUES (?, ?, date('now'), ?)", (asset_id, borrower_id, due_date))
        cursor.execute("UPDATE assets SET status = 'Borrowed' WHERE asset_id = ?", (asset_id,))
        conn.commit()
        return True, "Asset borrowed successfully!"

def return_asset(loan_id) :
    with get_conn() as conn:
        cursor=conn.cursor()
        cursor.execute('''
        UPDATE assets
        SET status = 'Available'
        WHERE asset_id = (
            SELECT asset_id
            FROM loans
            WHERE loan_id = ?
        )''', (loan_id,))
        cursor.execute("UPDATE loans SET return_date = date('now') WHERE loan_id = ? AND return_date IS NULL", (loan_id,))
        conn.commit()
        return True, "Asset returned successfully!"

def get_loans() :
    with get_conn() as conn:
        cursor=conn.cursor()
        cursor.execute('''
        SELECT l.loan_id, 
                a.tag_number, 
                a.name AS asset_name, 
                b.full_name AS borrower_name, 
                l.borrow_date, 
                l.due_date, 
                l.return_date
            FROM loans l
            JOIN assets a ON l.asset_id = a.asset_id
            JOIN borrowers b ON l.borrower_id = b.borrower_id
        ''')
        return cursor.fetchall()