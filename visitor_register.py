from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox

class VisitorRegisterWindow(QtWidgets.QMainWindow):
    def __init__(self, conn):
        super().__init__()
        uic.loadUi("ui/visitor_registration.ui", self)
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.btnRegister.clicked.connect(self.register_visitor)

    def register_visitor(self):
        firstname = self.lineEditFirstName.text().strip()
        lastname = self.lineEditLastName.text().strip()
        cnic = self.lineEditCnic.text().strip()
        phone = self.lineEditPhone.text().strip()
        email = self.lineEditEmail.text().strip()
        password = self.lineEditPassword.text().strip()

        if not firstname or not lastname or not email or not password:
            QMessageBox.warning(self, "Input Error", "Firstname, Lastname, Email, and Password are required")
            return

        try:
            # Check if email exists
            self.cursor.execute("SELECT login_id FROM Login WHERE email = ?", (email,))
            if self.cursor.fetchone():
                QMessageBox.warning(self, "Duplicate", "Email already registered")
                return

            # Insert into Visitors table
            self.cursor.execute(
                "INSERT INTO Visitors (firstName, lastName, CNIC, PhoneNumber, email, password) VALUES (?, ?, ?, ?, ?, ?)",
                (firstname, lastname, cnic if cnic else None, phone if phone else None, email, password)
            )
            self.conn.commit()

            # Insert into Login table
            self.cursor.execute(
                "INSERT INTO Login (email, password, role) VALUES (?, ?, ?)",
                (email, password, 'Visitor')
            )
            self.conn.commit()

            QMessageBox.information(self, "Success", "Visitor registered successfully!")
            self.close()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))
