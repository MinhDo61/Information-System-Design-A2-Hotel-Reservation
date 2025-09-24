import sqlite3

DB_FILE = "hotel.db"  # đổi tên nếu bạn đặt DB khác

def ensure_room_number():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    # Lấy thông tin các cột trong bảng Room
    cur.execute("PRAGMA table_info(Room)")
    cols = [row[1] for row in cur.fetchall()]

    # Nếu chưa có cột roomNumber thì thêm
    if "roomNumber" not in cols:
        print("Adding column roomNumber...")
        cur.execute("ALTER TABLE Room ADD COLUMN roomNumber TEXT")
        conn.commit()
        print("Column roomNumber added.")
    else:
        print("Column roomNumber already exists.")

    conn.close()


if __name__ == "__main__":
    ensure_room_number()
