from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox

class AdminRegisterWindow(QtWidgets.QMainWindow):
    def __init__(self, conn):
        super().__init__()
        uic.loadUi("ui/admin_registration.ui", self)
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.btnRegister.clicked.connect(self.register_admin)

    def register_admin(self):
        firstname = self.lineEditFirstName.text().strip()
        lastname = self.lineEditLastName.text().strip()
        cnic = self.lineEditCnic.text().strip()
        phone = self.lineEditPhone.text().strip()
        email = self.lineEditWorkEmail.text().strip()
        password = self.lineEditPassword.text().strip()

        if not firstname or not lastname or not email or not password:
            QMessageBox.warning(self, "Input Error", "Firstname, Lastname, Email, and Password are required")
            return

        try:
            # Check if email already exists in Login table
            self.cursor.execute("SELECT login_id FROM Login WHERE email = ?", (email,))
            if self.cursor.fetchone():
                QMessageBox.warning(self, "Duplicate", "Email already registered")
                return

            # Insert into Admins table
            self.cursor.execute(
                "INSERT INTO Admins (firstname, lastname, CNIC, PhoneNumber, email, password) VALUES (?, ?, ?, ?, ?, ?)",
                (firstname, lastname, cnic if cnic else None, phone if phone else None, email, password)
            )
            self.conn.commit()

            # Insert into Login table
            self.cursor.execute(
                "INSERT INTO Login (email, password, role) VALUES (?, ?, ?)",
                (email, password, 'Admin')
            )
            self.conn.commit()

            QMessageBox.information(self, "Success", "Admin registered successfully!")
            self.close()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))
