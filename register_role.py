from PyQt6 import QtWidgets, uic
from admin_register import AdminRegisterWindow
from artist_register import ArtistRegisterWindow
from visitor_register import VisitorRegisterWindow

class RegisterRoleWindow(QtWidgets.QMainWindow):
    def __init__(self, conn):
        super().__init__()
        uic.loadUi("ui/whoareyou.ui", self)  # UI has btnAdmin, btnArtist, btnVisitor
        self.conn = conn

        self.buttonAdmin.clicked.connect(self.open_admin_register)
        self.buttonArtist.clicked.connect(self.open_artist_register)
        self.buttonVisitor.clicked.connect(self.open_visitor_register)

    def open_admin_register(self):
        self.admin_window = AdminRegisterWindow(self.conn)
        self.admin_window.show()
        self.close()

    def open_artist_register(self):
        self.artist_window = ArtistRegisterWindow(self.conn)
        self.artist_window.show()
        self.close()

    def open_visitor_register(self):
        self.visitor_window = VisitorRegisterWindow(self.conn)
        self.visitor_window.show()
        self.close()
