from PyQt6 import uic, QtWidgets
import pyodbc

DB_NAME = "ArtGallery2"

def get_db():
    return pyodbc.connect(
        "Driver={SQL Server};"
        "Server=Niha-Shahzeb\\MYSQLSERVER1;"
        f"Database={DB_NAME};"
        "Trusted_Connection=yes;"
    )

# class AdminController:
#     def __init__(self, admin_id):
#         super().__init__()
#         self.admin_id = admin_id
#         # Load dashboard screen
#         self.dashboard = uic.loadUi("ui/admin_menu.ui")
#         self.dashboard.btnSchedule.clicked.connect(self.open_create_exhibition)
#         # self.dashboard.btnView.clicked.connect(self.open_view_exhibition)
#         self.dashboard.show()

#     def open_create_exhibition(self):
#         from create_exhibition import CreateExhibitionUI
#         self.dashboard.close()
#         self.create_window = CreateExhibitionUI(self,self.admin_id)
#         self.create_window.show()
#         # self.close()

#     def open_assign_artwork(self, exhibition_id, admin_id):
#         from assign_artwork import AssignArtworkWindow
#         self.assign_window = AssignArtworkWindow(self, exhibition_id, admin_id)
#         self.assign_window.show()
    
#     def open_admin_menu(self, admin_id):
#         from admin_menu import AdminMenuWindow
#         self.menu_window = AdminMenuWindow(admin_id)
#         self.menu_window.show()
    
#     def open_scheduled_exhibitions(self):
#         from scheduled_exhibitions import ScheduledExhibitionsWindow
#         self.scheduled_window = ScheduledExhibitionsWindow(self)
#         self.scheduled_window.show()

    # def open_edit_exhibition(self, exhibition_id):
    #     from edit_exhibition import EditExhibitionWindow
    #     self.edit_window = EditExhibitionWindow(self, exhibition_id)
    #     self.edit_window.show()

class AdminController:
    def __init__(self, admin_id):
        super().__init__()
        self.admin_id = admin_id
        self.open_admin_menu()

    def open_admin_menu(self):
        from admin_menu import AdminMenuWindow
        try:
            self.dashboard.close()
        except:
            pass

        self.menu_window = AdminMenuWindow(self)
        self.menu_window.show()

    def open_create_exhibition(self):
        from create_exhibition import CreateExhibitionUI
        self.menu_window.close()
        self.create_window = CreateExhibitionUI(self, self.admin_id)
        self.create_window.show()

    def open_assign_artwork(self, exhibition_id, admin_id):
        from assign_artwork import AssignArtworkWindow
        self.assign_window = AssignArtworkWindow(self, exhibition_id, admin_id)
        self.assign_window.show()

    def open_scheduled_exhibitions(self):
        from scheduled_exhibitions import ScheduledExhibitionsWindow
        self.menu_window.close()
        self.scheduled_window = ScheduledExhibitionsWindow(self)
        self.scheduled_window.show()
    
    def open_edit_exhibition(self, exhibition_id):
        from edit_exhibition import EditExhibitionWindow
        self.edit_window = EditExhibitionWindow(self, exhibition_id)
        self.edit_window.show()
    
    # Inside AdminController
    def edit_exhibition_artworks(self, exhibition_id):
        from edit_exhibition_artwork import EditExhibitionArtworkWindow
        self.edit_artwork_window = EditExhibitionArtworkWindow(self, exhibition_id)
        self.edit_artwork_window.show()




