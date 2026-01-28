
from PyQt6 import uic, QtWidgets
from PyQt6.QtWidgets import QMessageBox
from admin_controller import AdminController  
from admin_service import AdminService 
from PyQt6.QtCore import QDate       

class CreateExhibitionUI(QtWidgets.QWidget):
    def __init__(self, controller, admin_id):
        super().__init__()
        uic.loadUi("ui/schedule_exhibition_admin.ui", self)  

        self.controller = controller
        self.admin_id = admin_id
        self.admin_service = AdminService()

        self.dateEditStart.setDisplayFormat("dd/MM/yyyy")
        self.dateEditEnd.setDisplayFormat("dd/MM/yyyy")

        today = QDate.currentDate()
        self.dateEditStart.setMinimumDate(today)
        self.dateEditEnd.setMinimumDate(today)


        self.cancelButton.clicked.connect(self.go_back)
        self.nextButton.clicked.connect(self.create_exhibition)

    def go_back(self):
        """Go back to admin menu."""
        self.close()  
        self.controller.open_admin_menu()

    # def create_exhibition(self):
    #     """Validate input and create exhibition, then open assign artwork."""
    #     name = self.nameInput.text().strip()
    #     theme = self.themeInput.text().strip()
    #     location = self.locationInput.text().strip()
    #     ticket_price = self.ticketPriceInput.text().strip()
    #     start_date = self.dateEditStart.date().toString("yyyy-MM-dd")
    #     end_date = self.dateEditEnd.date().toString("yyyy-MM-dd")

    #     if not name or not theme or not location or not ticket_price:
    #         QMessageBox.warning(self, "Input Error", "Please fill all the fields.")
    #         return

    #     try:
    #         ticket_price = float(ticket_price)
    #     except ValueError:
    #         QMessageBox.warning(self, "Input Error", "Ticket price must be a number.")
    #         return

    #     data = {
    #         "admin_id":self.admin_id,
    #         "name":name,
    #         "theme":theme,
    #         "location":location,
    #         "start_date":start_date,
    #         "end_date":end_date,
    #         "ticketPrice":ticket_price
    #     }
    #     exhibition_id = self.admin_service.create_exhibition(data)

    def create_exhibition(self):
        """Validate input and create exhibition, then open assign artwork."""
        
        name = self.nameInput.text().strip()
        theme = self.themeInput.text().strip()
        location = self.locationInput.text().strip()
        ticket_price = self.ticketPriceInput.text().strip()

        start_qdate = self.dateEditStart.date()
        end_qdate = self.dateEditEnd.date()
        today = QDate.currentDate()

        if not name or not theme or not location or not ticket_price:
            QMessageBox.warning(self, "Input Error", "Please fill all the fields.")
            return

        try:
            ticket_price = float(ticket_price)
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Ticket price must be a number.")
            return

        if start_qdate < today:
            QMessageBox.warning(
                self,
                "Invalid Date",
                "Start date cannot be before today."
            )
            return
        if end_qdate < start_qdate:
            QMessageBox.warning(
                self,
                "Invalid Date",
                "End date cannot be before start date."
            )
            return
        start_date = start_qdate.toString("yyyy-MM-dd")
        end_date = end_qdate.toString("yyyy-MM-dd")

        data = {
            "admin_id": self.admin_id,
            "name": name,
            "theme": theme,
            "location": location,
            "start_date": start_date,
            "end_date": end_date,
            "ticketPrice": ticket_price
        }

        exhibition_id = self.admin_service.create_exhibition(data)


        if exhibition_id is not None:
            QMessageBox.information(self, "Success", "Exhibition created successfully!")
            self.open_assign_artwork(exhibition_id)
        else:
            QMessageBox.critical(self, "Error", "Failed to create exhibition. Try again.")

    def open_assign_artwork(self, exhibition_id):
        """Open the Assign Artwork window after creating exhibition."""
        self.close()
        self.controller.open_assign_artwork(exhibition_id, self.admin_id)
