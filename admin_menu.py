from PyQt6 import uic, QtWidgets

class AdminMenuWindow(QtWidgets.QMainWindow):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("ui/admin_menu.ui", self)

        self.controller = controller

        self.btnSchedule.clicked.connect(self.controller.open_create_exhibition)
        self.btnView.clicked.connect(self.controller.open_scheduled_exhibitions)
