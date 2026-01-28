from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox, QTableWidgetItem
from PyQt6.QtGui import QPixmap
import os
from artist_service import ArtistService  # Add a method get_artworks_by_exhibition(exhibition_id)

class ViewExhibitionArtworksWindow(QtWidgets.QMainWindow):
    def __init__(self, controller, exhibition_id, conn):
        super().__init__()
        uic.loadUi("ui/view_exhibition_artwork_visitor.ui", self)  # Create this UI file

        self.controller = controller
        self.exhibition_id = exhibition_id
        self.conn = conn
        self.artist_service = ArtistService(conn, artist_id=0)  # no artist_id needed here

        self.load_artworks()

        # Connect back button
        self.backButton.clicked.connect(self.go_back)

    def load_artworks(self):
        """Load artworks belonging to this exhibition"""
        try:
            artworks = self.artist_service.get_artworks_by_exhibition(self.exhibition_id)
            self.artworksTable.setRowCount(0)

            for row_index, art in enumerate(artworks):
                self.artworksTable.insertRow(row_index)
                self.artworksTable.setItem(row_index, 0, QTableWidgetItem(str(art['artwork_id'])))
                self.artworksTable.setItem(row_index, 1, QTableWidgetItem(art['title']))
                self.artworksTable.setItem(row_index, 2, QTableWidgetItem(art['category']))
                self.artworksTable.setItem(row_index, 3, QTableWidgetItem(art['description']))
                status = art['status'] if art['status'] else 'Available'
                self.artworksTable.setItem(row_index, 4, QTableWidgetItem(status))
                self.artworksTable.setItem(row_index, 5, QTableWidgetItem(str(art['price'])))

                # Image thumbnail
                label = QtWidgets.QLabel()
                label.setScaledContents(True)
                if art['imageLink'] and os.path.exists(art['imageLink']):
                    pixmap = QPixmap(art['imageLink']).scaled(100, 100)
                    label.setPixmap(pixmap)
                else:
                    label.setText("No Image")
                self.artworksTable.setCellWidget(row_index, 6, label)

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load artworks: {e}")

    def go_back(self):
        """Return to exhibition list"""
        self.close()
        self.controller.show()  # shows the previous exhibitions window
