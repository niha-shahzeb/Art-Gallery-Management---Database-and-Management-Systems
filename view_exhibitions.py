from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox, QPushButton, QTableWidgetItem
from artist_service import ArtistService  # make sure this has get_exhibitions_by_artist or get_all_exhibitions
from PyQt6.QtCore import Qt

class ViewExhibitionsWindow(QtWidgets.QMainWindow):
    def __init__(self, controller, artist_id, conn):
        super().__init__()
        uic.loadUi("ui/artist_view_exhibitions.ui", self)  # Create this UI file

        self.controller = controller
        self.artist_id = artist_id
        self.conn = conn
        self.artist_service = ArtistService(conn, artist_id)

        self.load_exhibitions()

        # Connect back button
        self.btnBack.clicked.connect(self.go_back)

    def load_exhibitions(self):
        """Load exhibitions into table"""
        try:
            exhibitions = self.artist_service.get_all_exhibitions()  # Or get_exhibitions_by_artist if filtered
            self.tableExhibitions.setRowCount(0)

            for row_index, ex in enumerate(exhibitions):
                self.tableExhibitions.insertRow(row_index)
                self.tableExhibitions.setItem(row_index, 0, QTableWidgetItem(str(ex['exhibition_id'])))
                self.tableExhibitions.setItem(row_index, 1, QTableWidgetItem(ex['name']))
                self.tableExhibitions.setItem(row_index, 2, QTableWidgetItem(ex['location']))
                self.tableExhibitions.setItem(row_index, 3, QTableWidgetItem(str(ex['start_date'])))
                self.tableExhibitions.setItem(row_index, 4, QTableWidgetItem(str(ex['end_date'])))
                self.tableExhibitions.setItem(row_index, 5, QTableWidgetItem(ex['theme']))
                self.tableExhibitions.setItem(row_index, 6, QTableWidgetItem(str(ex['ticketPrice'])))

                # Add button in last column
                btnView = QPushButton("View Artworks")
                btnView.clicked.connect(lambda checked, ex_id=ex['exhibition_id']: self.open_exhibition_artworks(ex_id))
                self.tableExhibitions.setCellWidget(row_index, 7, btnView)

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load exhibitions: {e}")

    def open_exhibition_artworks(self, exhibition_id):
        """Open the artworks of a specific exhibition"""
        from view_exhibition_artworks import ViewExhibitionArtworksWindow
        self.exh_art_window = ViewExhibitionArtworksWindow(self, exhibition_id, self.conn)
        self.exh_art_window.show()
        self.hide()

    def go_back(self):
        """Return to artist menu"""
        self.close()
        self.controller.show_artist_menu()
