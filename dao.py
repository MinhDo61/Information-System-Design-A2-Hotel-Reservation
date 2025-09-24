# dao.py
import sqlite3
from datetime import datetime

DATE_FMT = "%Y-%m-%d"

class DAO:
    def __init__(self, db_path="hotel.db"):
        self.conn = sqlite3.connect(db_path)
        self._ensure_schema()

    def _ensure_schema(self):
        cur = self.conn.cursor()

        # Guest table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Guest (
            guestID INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            email TEXT
        )
        """)

        # Room table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Room (
            roomID INTEGER PRIMARY KEY AUTOINCREMENT,
            roomNumber TEXT UNIQUE,
            type TEXT,
            price REAL,
            capacity INTEGER,
            status TEXT
        )
        """)

        # Service table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Service (
            serviceID INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            price REAL
        )
        """)

        # Reservation table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Reservation (
            reservationID INTEGER PRIMARY KEY AUTOINCREMENT,
            guestID INTEGER,
            checkInDate TEXT,
            checkOutDate TEXT,
            status TEXT,
            total REAL
        )
        """)

        # ReservationRoom table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS ReservationRoom (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reservationID INTEGER,
            roomID INTEGER,
            extraBed INTEGER
        )
        """)

        # Payment table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Payment (
            paymentID INTEGER PRIMARY KEY AUTOINCREMENT,
            reservationID INTEGER,
            amount REAL,
            method TEXT,
            date TEXT
        )
        """)

        self.conn.commit()

    # ---------- Guest ----------
    def add_guest(self, name, phone=None, email=None):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO Guest (name, phone, email) VALUES (?, ?, ?)", (name, phone, email))
        self.conn.commit()
        return cur.lastrowid

    def get_guests(self):
        cur = self.conn.cursor()
        cur.execute("SELECT guestID, name, phone, email FROM Guest ORDER BY guestID")
        return cur.fetchall()

    def update_guest(self, guest_id, name=None, phone=None, email=None):
        cur = self.conn.cursor()
        fields, values = [], []
        if name is not None:
            fields.append("name=?")
            values.append(name)
        if phone is not None:
            fields.append("phone=?")
            values.append(phone)
        if email is not None:
            fields.append("email=?")
            values.append(email)

        if fields:
            values.append(guest_id)
            cur.execute(f"UPDATE Guest SET {', '.join(fields)} WHERE guestID=?", values)
            self.conn.commit()

    def delete_guest(self, guest_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM Guest WHERE guestID=?", (guest_id,))
        self.conn.commit()

    # ---------- Room ----------
    def add_room(self, number, rtype, price, capacity, status="available"):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO Room (roomNumber, type, price, capacity, status) VALUES (?, ?, ?, ?, ?)",
            (number, rtype, price, capacity, status)
        )
        self.conn.commit()
        return cur.lastrowid

    def get_rooms(self):
        cur = self.conn.cursor()
        cur.execute("SELECT roomID, roomNumber, type, price, capacity, status FROM Room ORDER BY roomID")
        return cur.fetchall()

    def update_room(self, room_id, number=None, rtype=None, price=None, capacity=None, status=None):
        cur = self.conn.cursor()
        fields, values = [], []
        if number is not None:
            fields.append("roomNumber=?")
            values.append(number)
        if rtype is not None:
            fields.append("type=?")
            values.append(rtype)
        if price is not None:
            fields.append("price=?")
            values.append(price)
        if capacity is not None:
            fields.append("capacity=?")
            values.append(capacity)
        if status is not None:
            fields.append("status=?")
            values.append(status)

        if fields:
            values.append(room_id)
            cur.execute(f"UPDATE Room SET {', '.join(fields)} WHERE roomID=?", values)
            self.conn.commit()

    def delete_room(self, room_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM Room WHERE roomID=?", (room_id,))
        self.conn.commit()

    # ---------- Service ----------
    def add_service(self, description, price):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO Service (description, price) VALUES (?, ?)", (description, price))
        self.conn.commit()
        return cur.lastrowid

    def get_services(self):
        cur = self.conn.cursor()
        cur.execute("SELECT serviceID, description, price FROM Service ORDER BY serviceID")
        return cur.fetchall()

    def update_service(self, service_id, description=None, price=None):
        cur = self.conn.cursor()
        fields, values = [], []
        if description is not None:
            fields.append("description=?")
            values.append(description)
        if price is not None:
            fields.append("price=?")
            values.append(price)

        if fields:
            values.append(service_id)
            cur.execute(f"UPDATE Service SET {', '.join(fields)} WHERE serviceID=?", values)
            self.conn.commit()

    def delete_service(self, service_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM Service WHERE serviceID=?", (service_id,))
        self.conn.commit()

    # ---------- Reservation ----------
    def add_reservation(self, guest_id, checkin, checkout, status="active", total=0.0):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO Reservation (guestID, checkInDate, checkOutDate, status, total) VALUES (?, ?, ?, ?, ?)",
            (guest_id, checkin, checkout, status, total)
        )
        self.conn.commit()
        return cur.lastrowid

    def get_reservations(self):
        cur = self.conn.cursor()
        cur.execute("SELECT reservationID, guestID, checkInDate, checkOutDate, status, total FROM Reservation ORDER BY checkInDate DESC")
        return cur.fetchall()

    def get_reservation_details(self, reservation_id):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM Reservation WHERE reservationID=?", (reservation_id,))
        res = cur.fetchone()
        cur.execute("SELECT roomID, extraBed FROM ReservationRoom WHERE reservationID=?", (reservation_id,))
        rooms = cur.fetchall()
        cur.execute("SELECT paymentID, amount, method, date FROM Payment WHERE reservationID=?", (reservation_id,))
        payments = cur.fetchall()
        return {
            'reservation': res,
            'rooms': rooms,
            'payments': payments
        }

    def cancel_reservation(self, reservation_id):
        cur = self.conn.cursor()
        cur.execute("UPDATE Reservation SET status='cancelled' WHERE reservationID=?", (reservation_id,))
        self.conn.commit()

    # ---------- Payment ----------
    def add_payment(self, reservation_id, amount, method, date_str=None):
        if date_str is None:
            date_str = datetime.now().strftime(DATE_FMT)
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO Payment (reservationID, amount, method, date) VALUES (?, ?, ?, ?)",
            (reservation_id, amount, method, date_str)
        )
        self.conn.commit()
        return cur.lastrowid

    # ---------- Reporting ----------
    def revenue_between(self, date_from, date_to):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT SUM(total) FROM Reservation WHERE checkInDate >= ? AND checkInDate <= ? AND status='active'",
            (date_from, date_to)
        )
        s = cur.fetchone()[0]
        return s or 0.0

    def occupancy_between(self, date_from, date_to):
        cur = self.conn.cursor()
        cur.execute(
            "SELECT COUNT(*) FROM Reservation WHERE NOT (checkOutDate <= ? OR checkInDate >= ?) AND status='active'",
            (date_from, date_to)
        )
        return cur.fetchone()[0]


# Singleton instance
DB = DAO()
