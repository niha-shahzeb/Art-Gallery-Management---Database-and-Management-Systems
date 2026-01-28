from PyQt6 import uic, QtWidgets
from PyQt6.QtWidgets import QMessageBox
from admin_service import AdminService
from PyQt6.QtWidgets import QComboBox

class ScheduledExhibitionsWindow(QtWidgets.QWidget):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("ui/exhibition_admin.ui", self)

        self.controller = controller
        self.admin_service = AdminService()

        self.load_exhibitions()

        self.backButton.clicked.connect(self.go_back)
        self.editButton.clicked.connect(self.edit_exhibition)

    def load_exhibitions(self):
        """Load all scheduled exhibitions into the table"""
        try:
            exhibitions = self.admin_service.get_all_exhibitions()

            self.exhibitionTable.setRowCount(len(exhibitions))

            for row, ex in enumerate(exhibitions):
                self.exhibitionTable.setItem(row, 0, QtWidgets.QTableWidgetItem(str(ex['exhibition_id'])))
                self.exhibitionTable.setItem(row, 1, QtWidgets.QTableWidgetItem(ex['name']))
                self.exhibitionTable.setItem(row, 2, QtWidgets.QTableWidgetItem(ex['location']))
                self.exhibitionTable.setItem(row, 3, QtWidgets.QTableWidgetItem(str(ex['startDate'])))
                self.exhibitionTable.setItem(row, 4, QtWidgets.QTableWidgetItem(str(ex['endDate'])))
                self.exhibitionTable.setItem(row, 5, QtWidgets.QTableWidgetItem(ex['theme']))
                self.exhibitionTable.setItem(row, 6, QtWidgets.QTableWidgetItem(str(ex['ticketPrice'])))

                # If need displayed artworks combined as comma-separated list:
                # artworks = self.admin_service.get_artworks_for_exhibition(ex['exhibition_id'])
                # artwork_names = ", ".join([a['artworkName'] for a in artworks])
                # self.exhibitionTable.setItem(row, 7, QtWidgets.QTableWidgetItem(artwork_names))

                artworks = self.admin_service.get_artworks_for_exhibition(ex['exhibition_id'])
                combo = QComboBox()
                for a in artworks:
                    combo.addItem(a['artworkName'])
                self.exhibitionTable.setCellWidget(row, 7, combo)

        except Exception as e:
            print("DB Error:", e)

    def edit_exhibition(self):
        """Open edit screen for selected exhibition"""
        ex_id = self.editIdInput.text().strip()

        if ex_id == "":
            QMessageBox.warning(self, "Error", "Please enter an Exhibition ID.")
            return

        if not ex_id.isdigit():
            QMessageBox.warning(self, "Error", "Exhibition ID must be a number.")
            return

        ex_id = int(ex_id)

        if not self.admin_service.exhibition_exists(ex_id):
            QMessageBox.warning(self, "Error", "Exhibition ID does not exist.")
            return

        self.controller.open_edit_exhibition(ex_id)
        self.close()

    def go_back(self):
        self.close()
        self.controller.open_admin_menu()
