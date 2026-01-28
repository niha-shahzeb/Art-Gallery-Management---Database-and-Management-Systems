# # WORKING PERFECTLY FINE WITH THE DATABSE! 

# import sys
# import pyodbc
# from PyQt6 import QtWidgets, uic


# # ---------- DATABASE CONNECTION ----------

# def get_connection():
#     return pyodbc.connect(
#         "Driver={SQL Server};"
#         "Server=Niha-Shahzeb\\MYSQLSERVER1;"
#         "Database=ArtGallery2;"
#         "Trusted_Connection=yes;"
#     )


# LOGIN_UI = "ui/login.ui"
# REGISTER_CHOICE_UI = "ui/whoareyou.ui"
# ADMIN_REG_UI = "ui/admin_registration.ui"
# VISITOR_REG_UI = "ui/visitor_registration.ui"
# ARTIST_REG_UI = "ui/artist_registration.ui"


# class LoginWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller):
#         super().__init__()
#         uic.loadUi(LOGIN_UI, self)
#         self.controller = controller

#         self.buttonLogin.clicked.connect(self.on_login_clicked)
#         self.labelRegister.linkActivated.connect(self.on_register_here_clicked)

#     def on_login_clicked(self):
#         line_edits = self.findChildren(QtWidgets.QLineEdit)

#         if len(line_edits) < 2:
#             QtWidgets.QMessageBox.warning(self, "Error", "Login UI missing fields!")
#             return

#         email = line_edits[0].text()
#         password = line_edits[1].text()

#         if not email or not password:
#             QtWidgets.QMessageBox.warning(self, "Error", "Please enter email and password.")
#             return

#         conn = self.controller.get_db()
#         cursor = conn.cursor()

#         cursor.execute("""
#             SELECT login_id, role FROM Login
#             WHERE email = ? AND password = ?
#         """, (email, password))

#         row = cursor.fetchone()
#         if row:
#             login_id, role = row
#             QtWidgets.QMessageBox.information(self, "Success", f"Logged in as {role}")
#         else:
#             QtWidgets.QMessageBox.warning(self, "Error", "Incorrect email or password.")


#     def on_register_here_clicked(self, _link):
#         self.controller.show_register_choice()


# class RegisterChoiceWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller):
#         super().__init__()
#         uic.loadUi(REGISTER_CHOICE_UI, self)
#         self.controller = controller

#         self.buttonAdmin.clicked.connect(self.controller.show_admin_registration)
#         self.buttonVisitor.clicked.connect(self.controller.show_visitor_registration)
#         self.buttonArtist.clicked.connect(self.controller.show_artist_registration)


# class AdminRegistrationWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller):
#         super().__init__()
#         uic.loadUi(ADMIN_REG_UI, self)
#         self.controller = controller

#         self.btnCancel.clicked.connect(self.on_cancel)
#         self.btnRegister.clicked.connect(self.on_register)

#     def on_cancel(self):
#         self.controller.show_register_choice()

#     def on_register(self):
#         line_edits = self.findChildren(QtWidgets.QLineEdit)

#         if len(line_edits) < 5:
#             QtWidgets.QMessageBox.warning(self, "Error", "Missing fields!")
#             return

#         firstname = line_edits[0].text()
#         lastname = line_edits[1].text()
#         cnic = line_edits[2].text()
#         phone = line_edits[3].text()
#         email = line_edits[4].text()
#         password = line_edits[5].text()

#         if not firstname or not lastname or not cnic or not phone or not email or not password:
#             QtWidgets.QMessageBox.warning(self, "Error", "All fields required.")
#             return

#         try:
#             conn = self.controller.get_db()
#             cursor = conn.cursor()

#             # insert into Admins
#             cursor.execute("""
#                 INSERT INTO Admins (firstname, lastname, CNIC, PhoneNumber, email, password)
#                 OUTPUT inserted.admin_id
#                 VALUES (?, ?, ?, ?, ?, ?)
#             """, (firstname, lastname, cnic, phone, email, password))

#             admin_id = cursor.fetchone()[0]

#             # insert into Login
#             cursor.execute("""
#                 INSERT INTO Login (email, password, role)
#                 VALUES (?, ?, 'Admin')
#             """, (email, password))

#             conn.commit()

#             QtWidgets.QMessageBox.information(self, "Success", "Admin Registered!")
#             self.controller.show_login()

#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self, "Database Error", str(e))



# class VisitorRegistrationWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller):
#         super().__init__()
#         uic.loadUi(VISITOR_REG_UI, self)
#         self.controller = controller

#         self.btnCancel.clicked.connect(self.on_cancel)
#         self.btnRegister.clicked.connect(self.on_register)

#     def on_cancel(self):
#         self.controller.show_register_choice()

#     def on_register(self):
#         line_edits = self.findChildren(QtWidgets.QLineEdit)

#         if len(line_edits) < 5:
#             QtWidgets.QMessageBox.warning(self, "Error", "Registration UI missing fields!")
#             return

#         firstname = line_edits[0].text()
#         lastname = line_edits[1].text()
#         cnic = line_edits[2].text()
#         phone = line_edits[3].text()
#         email = line_edits[4].text()
#         password = line_edits[5].text()

#         if not firstname or not lastname or not cnic or not phone or not email or not password:
#             QtWidgets.QMessageBox.warning(self, "Error", "All fields are required.")
#             return

#         try:
#             conn = self.controller.get_db()
#             cursor = conn.cursor()

#             # Insert into Visitors
#             cursor.execute("""
#                 INSERT INTO Visitors (firstName, lastName, CNIC, PhoneNumber, email, password)
#                 OUTPUT inserted.visitor_id
#                 VALUES (?, ?, ?, ?, ?, ?)
#             """, (firstname, lastname, cnic, phone, email, password))

#             visitor_id = cursor.fetchone()[0]

#             # Insert into Login
#             cursor.execute("""
#                 INSERT INTO Login (email, password, role)
#                 VALUES (?, ?, 'Visitor')
#             """, (email, password))

#             conn.commit()

#             QtWidgets.QMessageBox.information(self, "Success", "Visitor Registered!")
#             self.controller.show_login()

#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self, "Database Error", str(e))



# class ArtistRegistrationWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller):
#         super().__init__()
#         uic.loadUi(ARTIST_REG_UI, self)
#         self.controller = controller

#         self.btnCancel.clicked.connect(self.on_cancel)
#         self.btnRegister.clicked.connect(self.on_register)

#     def on_cancel(self):
#         self.controller.show_register_choice()

#     def on_register(self):
#         line_edits = self.findChildren(QtWidgets.QLineEdit)

#         if len(line_edits) < 6:
#             QtWidgets.QMessageBox.warning(self, "Error", "Missing fields!")
#             return

#         firstname = line_edits[0].text()
#         lastname = line_edits[1].text()
#         cnic = line_edits[2].text()
#         phone = line_edits[3].text()
#         email = line_edits[4].text()
#         password = line_edits[5].text()
#         portfolio = line_edits[6].text()

#         if not firstname or not lastname or not cnic or not phone or not email or not password or not portfolio:
#             QtWidgets.QMessageBox.warning(self, "Error", "All fields required.")
#             return

#         try:
#             conn = self.controller.get_db()
#             cursor = conn.cursor()

#             # Insert into Artists
#             cursor.execute("""
#                 INSERT INTO Artists (firstname, lastname, CNIC, PhoneNumber, email, password, portfolio)
#                 OUTPUT inserted.artist_id
#                 VALUES (?, ?, ?, ?, ?, ?, ?)
#             """, (firstname, lastname, cnic, phone, email, password, portfolio))

#             artist_id = cursor.fetchone()[0]

#             # Insert into Login
#             cursor.execute("""
#                 INSERT INTO Login (email, password, role)
#                 VALUES (?, ?, 'Artist')
#             """, (email, password))

#             conn.commit()

#             QtWidgets.QMessageBox.information(self, "Success", "Artist Registered!")
#             self.controller.show_login()

#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self, "Database Error", str(e))



# class AppController:

#     def __init__(self):
#         self.app = QtWidgets.QApplication(sys.argv)

#         self.login_window = LoginWindow(self)
#         self.register_choice_window = RegisterChoiceWindow(self)
#         self.admin_reg_window = AdminRegistrationWindow(self)
#         self.visitor_reg_window = VisitorRegistrationWindow(self)
#         self.artist_reg_window = ArtistRegistrationWindow(self)

#     def _hide_all(self):
#         self.login_window.hide()
#         self.register_choice_window.hide()
#         self.admin_reg_window.hide()
#         self.visitor_reg_window.hide()
#         self.artist_reg_window.hide()

#     def show_login(self):
#         self._hide_all()
#         self.login_window.show()

#     def show_register_choice(self):
#         self._hide_all()
#         self.register_choice_window.show()

#     def show_admin_registration(self):
#         self._hide_all()
#         self.admin_reg_window.show()

#     def show_visitor_registration(self):
#         self._hide_all()
#         self.visitor_reg_window.show()

#     def show_artist_registration(self):
#         self._hide_all()
#         self.artist_reg_window.show()

#     def run(self):
#         self.show_login()
#         sys.exit(self.app.exec())
#     def get_db(self):
#         if not hasattr(self, "_db_conn"):
#             self._db_conn = pyodbc.connect(
#                 "Driver={SQL Server};"
#                 "Server=Niha-Shahzeb\\MYSQLSERVER1;"
#                 "Database=ArtGallery2;"
#                 "Trusted_Connection=yes;"
#             )
#         return self._db_conn



# if __name__ == "__main__":
#     controller = AppController()
#     controller.run()

import sys
import pyodbc
from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox

# UI paths
LOGIN_UI = "ui/login.ui"
REGISTER_CHOICE_UI = "ui/whoareyou.ui"
ADMIN_REG_UI = "ui/admin_registration.ui"
VISITOR_REG_UI = "ui/visitor_registration.ui"
ARTIST_REG_UI = "ui/artist_registration.ui"

DB_NAME = "ArtGallery2"


def get_connection():
    return pyodbc.connect(
        "Driver={SQL Server};"
        "Server=Niha-Shahzeb\\MYSQLSERVER1;"
        f"Database={DB_NAME};"
        "Trusted_Connection=yes;"
    )


class LoginWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi(LOGIN_UI, self)
        self.controller = controller
        self.buttonLogin.clicked.connect(self.on_login_clicked)
        self.labelRegister.linkActivated.connect(self.on_register_here_clicked)

    def on_login_clicked(self):
        email = self.lineEditEmail.text().strip()
        password = self.lineEditPassword.text().strip()
        if not email or not password:
            QMessageBox.warning(self, "Error", "Please enter email and password.")
            return

        conn = self.controller.get_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT login_id, role FROM Login WHERE email=? AND password=?",
            (email, password)
        )
        row = cursor.fetchone()
        if row:
            login_id, role = row
            if role == 'Admin':
                cursor.execute("SELECT admin_id FROM Admins WHERE email=?", (email,))
                admin_id = cursor.fetchone()[0]
                from admin_controller import AdminController
                self.controller._hide_all()
                self.controller.admin_controller = AdminController(admin_id)
                # self.admin_controller.show()
                self.close()
            elif role == 'Artist':
                cursor.execute("SELECT artist_id FROM Artists WHERE email=?", (email,))
                artist_id = cursor.fetchone()[0]
                from artist_controller import ArtistController
                self.controller._hide_all()
                self.controller.artist_controller = ArtistController(artist_id)
                # self.artist_contoller.show()
                self.close()
            elif role == 'Visitor':
                QMessageBox.information(self, "Success", "Visitor login successful!")
                self.close()
            else:
                QMessageBox.warning(self, "Error", f"Unknown role: {role}")
        else:
            QMessageBox.warning(self, "Error", "Incorrect email or password.")

    def on_register_here_clicked(self, _link):
        email = self.lineEditEmail.text().strip()
        if email:
            conn = self.controller.get_db()
            cursor = conn.cursor()
            cursor.execute("SELECT 1 FROM Login WHERE email = ?", (email,))
            if cursor.fetchone():
                QMessageBox.warning(self, "Error", "Email already registered. Please login.")
                return
        self.controller.show_register_choice()


# ---------- REGISTER CHOICE WINDOW ----------
class RegisterChoiceWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi(REGISTER_CHOICE_UI, self)
        self.controller = controller
        self.buttonAdmin.clicked.connect(self.controller.show_admin_registration)
        self.buttonVisitor.clicked.connect(self.controller.show_visitor_registration)
        self.buttonArtist.clicked.connect(self.controller.show_artist_registration)


# ---------- ADMIN REGISTRATION ----------
class AdminRegistrationWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi(ADMIN_REG_UI, self)
        self.controller = controller
        self.btnCancel.clicked.connect(self.on_cancel)
        self.btnRegister.clicked.connect(self.on_register)

    def on_cancel(self):
        self.controller.show_register_choice()

    def on_register(self):
        line_edits = self.findChildren(QtWidgets.QLineEdit)
        if len(line_edits) < 6:
            QMessageBox.warning(self, "Error", "Missing fields!")
            return
        firstname, lastname, cnic, phone, email, password = [le.text().strip() for le in line_edits[:6]]
        if not all([firstname, lastname, cnic, phone, email, password]):
            QMessageBox.warning(self, "Error", "All fields required.")
            return

        conn = self.controller.get_db()
        cursor = conn.cursor()
        # Check duplicate email
        cursor.execute("SELECT 1 FROM Login WHERE email = ?", (email,))
        if cursor.fetchone():
            QMessageBox.warning(self, "Error", "Email already registered.")
            return

        cursor.execute("""
            INSERT INTO Admins (firstname, lastname, CNIC, PhoneNumber, email, password)
            OUTPUT inserted.admin_id
            VALUES (?, ?, ?, ?, ?, ?)
        """, (firstname, lastname, cnic, phone, email, password))
        admin_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO Login (email, password, role)
            VALUES (?, ?, 'Admin')
        """, (email, password))
        conn.commit()
        QMessageBox.information(self, "Success", "Admin Registered!")
        self.controller.show_login()


# ---------- VISITOR REGISTRATION ----------
class VisitorRegistrationWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi(VISITOR_REG_UI, self)
        self.controller = controller
        self.btnCancel.clicked.connect(self.on_cancel)
        self.btnRegister.clicked.connect(self.on_register)

    def on_cancel(self):
        self.controller.show_register_choice()

    def on_register(self):
        line_edits = self.findChildren(QtWidgets.QLineEdit)
        if len(line_edits) < 6:
            QMessageBox.warning(self, "Error", "Missing fields!")
            return
        firstname, lastname, cnic, phone, email, password = [le.text().strip() for le in line_edits[:6]]
        if not all([firstname, lastname, cnic, phone, email, password]):
            QMessageBox.warning(self, "Error", "All fields required.")
            return

        conn = self.controller.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM Login WHERE email = ?", (email,))
        if cursor.fetchone():
            QMessageBox.warning(self, "Error", "Email already registered.")
            return

        cursor.execute("""
            INSERT INTO Visitors (firstName, lastName, CNIC, PhoneNumber, email, password)
            OUTPUT inserted.visitor_id
            VALUES (?, ?, ?, ?, ?, ?)
        """, (firstname, lastname, cnic, phone, email, password))
        visitor_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO Login (email, password, role)
            VALUES (?, ?, 'Visitor')
        """, (email, password))
        conn.commit()
        QMessageBox.information(self, "Success", "Visitor Registered!")
        self.controller.show_login()


# ---------- ARTIST REGISTRATION ----------
class ArtistRegistrationWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi(ARTIST_REG_UI, self)
        self.controller = controller
        self.btnCancel.clicked.connect(self.on_cancel)
        self.btnRegister.clicked.connect(self.on_register)

    def on_cancel(self):
        self.controller.show_register_choice()

    def on_register(self):
        line_edits = self.findChildren(QtWidgets.QLineEdit)
        if len(line_edits) < 7:
            QMessageBox.warning(self, "Error", "Missing fields!")
            return
        firstname, lastname, cnic, phone, email, password, portfolio = [le.text().strip() for le in line_edits[:7]]
        if not all([firstname, lastname, cnic, phone, email, password, portfolio]):
            QMessageBox.warning(self, "Error", "All fields required.")
            return

        conn = self.controller.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM Login WHERE email = ?", (email,))
        if cursor.fetchone():
            QMessageBox.warning(self, "Error", "Email already registered.")
            return

        cursor.execute("""
            INSERT INTO Artists (firstname, lastname, CNIC, PhoneNumber, email, password, portfolio)
            OUTPUT inserted.artist_id
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (firstname, lastname, cnic, phone, email, password, portfolio))
        artist_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO Login (email, password, role)
            VALUES (?, ?, 'Artist')
        """, (email, password))
        conn.commit()
        QMessageBox.information(self, "Success", "Artist Registered!")
        self.controller.show_login()
