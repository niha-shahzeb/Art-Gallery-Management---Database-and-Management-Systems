# import sys
# from PyQt6 import QtWidgets, uic
# from admin_controller import AdminController
# from PyQt6.QtWidgets import QMessageBox
# import pyodbc

# DB_NAME = "ArtGallery2"

# def get_db():
#     return pyodbc.connect(
#         "Driver={SQL Server};"
#         "Server=Niha-Shahzeb\\MYSQLSERVER1;"
#         f"Database={DB_NAME};"
#         "Trusted_Connection=yes;"
#     )

# class LoginWindow(QtWidgets.QMainWindow):
#     def __init__(self):
#         super().__init__()
#         uic.loadUi("ui/login.ui", self)

#         self.buttonLogin.clicked.connect(self.on_login_clicked)

#     def on_login_clicked(self):
#         email = self.lineEditEmail.text()
#         password = self.lineEditPassword.text()

#         conn = get_db()
#         cursor = conn.cursor()

#         cursor.execute(
#             "SELECT admin_id FROM Admins WHERE email=? AND password=?",
#             (email, password)
#         )
#         result = cursor.fetchone()
#         if result:
#             admin_id = result[0]
#             self.admin_controller = AdminController(admin_id)
#             # self.admin_controller.show()
#             self.close()
#         else:
#             QMessageBox.warning(self, "Login Failed", "Incorrect credentials.")

# class App:
#     def run(self):
#         app = QtWidgets.QApplication(sys.argv)
#         win = LoginWindow()
#         win.show()
#         sys.exit(app.exec())

# if __name__ == "__main__":
#     App().run()


import sys
import pyodbc
from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox
from admin_controller import AdminController

DB_NAME = "ArtGallery2"

# ---------- DATABASE CONNECTION ----------
def get_db():
    return pyodbc.connect(
        "Driver={SQL Server};"
        "Server=Niha-Shahzeb\\MYSQLSERVER1;"
        f"Database={DB_NAME};"
        "Trusted_Connection=yes;"
    )


# ---------- LOGIN WINDOW ----------
class LoginWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/login.ui", self)
        conn=get_db()
        self.conn=conn

        self.buttonLogin.clicked.connect(self.on_login_clicked)
        self.labelRegister.linkActivated.connect(self.on_register_clicked)

    def on_login_clicked(self):
        email = self.lineEditEmail.text()
        password = self.lineEditPassword.text()

        if not email or not password:
            QMessageBox.warning(self, "Error", "Please enter email and password.")
            return

        conn = get_db()
        cursor = conn.cursor()

        # 🔹 CENTRAL LOGIN TABLE (RECOMMENDED)
        cursor.execute("""
            SELECT role FROM Login
            WHERE email = ? AND password = ?
        """, (email, password))

        row = cursor.fetchone()

        if not row:
            QMessageBox.warning(self, "Login Failed", "Incorrect credentials.")
            return

        role = row[0]

        # ================= ADMIN LOGIN =================
        if role == "Admin":
            cursor.execute(
                "SELECT admin_id FROM Admins WHERE email = ?",
                (email,)
            )
            admin_id = cursor.fetchone()[0]

            self.admin_controller = AdminController(admin_id)
            # self.admin_controller.show()
            self.close()

        # ================= ARTIST LOGIN =================
        elif role == "Artist":
            cursor.execute(
                "SELECT artist_id FROM Artists WHERE email = ?",
                (email,)
            )
            artist_id = cursor.fetchone()[0]

            from artist_controller import ArtistController

            self.artist_controller = ArtistController( conn,artist_id)
            self.artist_controller.show()

            self.close()

        else:
            QMessageBox.warning(self, "Error", "Invalid user role.")


    def on_register_clicked(self):
        from register_role import RegisterRoleWindow 
        self.register_window = RegisterRoleWindow(self.conn)  # keep a reference to avoid garbage collection
        self.register_window.show()

# ---------- APP ----------
class App:
    def run(self):
        app = QtWidgets.QApplication(sys.argv)
        win = LoginWindow()
        win.show()
        sys.exit(app.exec())


# ---------- ENTRY POINT ----------
if __name__ == "__main__":
    App().run()
