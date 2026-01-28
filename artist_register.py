from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox

class ArtistRegisterWindow(QtWidgets.QMainWindow):
    def __init__(self, conn):
        super().__init__()
        uic.loadUi("ui/artist_registration.ui", self)
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.btnRegister.clicked.connect(self.register_artist)

    def register_artist(self):
        firstname = self.lineEditFirstName.text().strip()
        lastname = self.lineEditLastName.text().strip()
        cnic = self.lineEditCnic.text().strip()
        phone = self.lineEditPhone.text().strip()
        email = self.lineEditEmail.text().strip()
        password = self.lineEditPassword.text().strip()
        portfolio = self.lineEditPortfolio.text().strip()

        if not firstname or not lastname or not email or not password or not portfolio:
            QMessageBox.warning(self, "Input Error", "All fields are required")
            return

        try:
            # Check if email already exists
            self.cursor.execute("SELECT login_id FROM Login WHERE email = ?", (email,))
            if self.cursor.fetchone():
                QMessageBox.warning(self, "Duplicate", "Email already registered")
                return

            # Insert into Artists table
            self.cursor.execute(
                "INSERT INTO Artists (firstname, lastname, CNIC, PhoneNumber, email, password, portfolio) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (firstname, lastname, cnic if cnic else None, phone if phone else None, email, password, portfolio)
            )
            self.conn.commit()

            # Insert into Login table
            self.cursor.execute(
                "INSERT INTO Login (email, password, role) VALUES (?, ?, ?)",
                (email, password, 'Artist')
            )
            self.conn.commit()

            QMessageBox.information(self, "Success", "Artist registered successfully!")
            self.close()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))
