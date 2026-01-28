from PyQt6 import QtWidgets, uic

class AdminDashboardUI(QtWidgets.QMainWindow):
    def __init__(self, controller, admin_id):
        super().__init__()
        uic.loadUi("ui/admin_menu.ui", self)

        self.controller = controller
        self.admin_id = admin_id

        # Buttons
        self.btnSchedule.clicked.connect(self.on_create_exhibition)
        self.btnView.clicked.connect(self.on_view_exhibitions)
        self.cancelButton.clicked.connect(self.on_logout)

    def on_create_exhibition(self):
        self.controller.show_create_exhibition(self.admin_id)

    def on_view_exhibitions(self):
        self.controller.show_view_exhibitions(self.admin_id)

    def on_logout(self):
        self.controller.show_login()
