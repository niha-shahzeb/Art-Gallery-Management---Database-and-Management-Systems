from PyQt6 import uic, QtWidgets
from PyQt6.QtWidgets import QMessageBox, QCheckBox
from admin_service import AdminService
from PyQt6.QtCore import QDate
from datetime import datetime, date

class EditExhibitionWindow(QtWidgets.QWidget):
    def __init__(self, controller, exhibition_id):
        super().__init__()
        uic.loadUi("ui/edit_exhibition_admin.ui", self)  
        self.controller = controller
        self.admin_service = AdminService()
        self.exhibition_id = exhibition_id

        self.load_exhibition_details()
        # self.load_artworks()

        self.nextButton.clicked.connect(self.save_and_continue)
        # self.nextButton.clicked.connect(lambda: (self.close(),self.controller.edit_exhibition_artworks(self.exhibition_id)))
        self.cancelButton.clicked.connect(self.go_back)



    def load_exhibition_details(self):
        """Load exhibition details into the edit form."""
        try:
            ex = self.admin_service.get_exhibition_by_id(self.exhibition_id)

            self.nameInput.setText(ex['name'])
            self.locationInput.setText(ex['location'])
            self.themeInput.setText(ex['theme'])

            start_date = datetime.strptime(ex['startDate'], "%Y-%m-%d").date()
            end_date = datetime.strptime(ex['endDate'], "%Y-%m-%d").date()
            self.startDateInput.setDate(QDate(start_date.year, start_date.month, start_date.day))
            self.endDateInput.setDate(QDate(end_date.year, end_date.month, end_date.day))

            today = QDate.currentDate()
            if self.startDateInput.date() < today or self.endDateInput.date() < today:
                QMessageBox.warning(self, "Invalid Date", "Start and end dates cannot be before today.")
                self.startDateInput.setDate(today)
                self.endDateInput.setDate(today)

            self.ticketPriceInput.setMaximum(100000.00)  
            self.ticketPriceInput.setDecimals(2)
            self.ticketPriceInput.setValue(float(ex['ticketPrice']))
            # self.load_artworks()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load exhibition details: {e}")
            print("Error loading exhibition:", e)

    def save_and_continue(self):
        try:
            self.save_changes()
            self.close()
            self.controller.edit_exhibition_artworks(self.exhibition_id)

        except Exception as e:
            QMessageBox.critical(self,"Error","failed!")



    def save_changes(self):
        """Save updated exhibition info and artworks"""
        name = self.nameInput.text().strip()
        location = self.locationInput.text().strip()
        theme = self.themeInput.text().strip()
        ticket_price = self.ticketPriceInput.value()
        start_date = self.startDateInput.date().toPyDate().strftime("%Y-%m-%d")
        end_date = self.endDateInput.date().toPyDate().strftime("%Y-%m-%d")

    

        self.admin_service.update_exhibition(
            self.exhibition_id, name, location, start_date, end_date, theme, ticket_price
        )

        QMessageBox.information(self, "Success", "Exhibition updated successfully!")
        # self.close()
        # self.controller.open_scheduled_exhibitions()  

    def go_back(self):
        self.close()
        self.controller.open_scheduled_exhibitions()
