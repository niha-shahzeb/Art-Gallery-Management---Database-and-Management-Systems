# from PyQt5 import uic
# from PyQt5.QtWidgets import QWidget, QTableWidgetItem

# class ViewArtworksWindow(QWidget):
#     def __init__(self, controller, artist_id):
#         super().__init__()
#         uic.loadUi("ui/view_your_artwork.ui", self)

#         self.controller = controller
#         self.artist_id = artist_id
        

#         self.goBackButton.clicked.connect(self.go_back)
#         self.load_artworks()

#     def go_back(self):
#         self.close()
#         self.controller.open_artist_menu()

#     def load_artworks(self):
#         artworks = self.controller.artist_service.get_artist_artworks(self.artist_id)
#         self.artworkTable.setRowCount(len(artworks))

#         for row, art in enumerate(artworks):
#             self.artworkTable.setItem(row, 0, QTableWidgetItem(str(art["title"])))
#             self.artworkTable.setItem(row, 1, QTableWidgetItem(str(art["description"])))
#             self.artworkTable.setItem(row, 2, QTableWidgetItem(str(art["image_path"])))

# from PyQt6 import uic, QtWidgets
# from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox
# from PyQt6.QtGui import QPixmap
# from artist_service import ArtistService
# import os
# from edit_artwork import EditArtworkWindow  # your edit artwork window


# class ViewArtworksWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller, artist_id, conn):
#         super().__init__()
#         uic.loadUi("ui/view_your_artwork.ui", self)  # Create this UI file
#         self.controller=controller
#         self.artist_id = artist_id
#         self.conn = conn
#         self.artist_service = ArtistService(conn)

#         self.load_artworks()

#         # After setting up the table and widgets
#         self.btnBack.clicked.connect(self.go_back)
#         self.btnEdit.clicked.connect(self.edit_selected_artwork)

# # Assuming you have a QLineEdit called lineEditArtworkID for the ID input


#     def load_artworks(self):
#         """Fetch artworks for the artist and display in table."""
#         artworks = self.artist_service.get_artworks_by_artist(self.artist_id)
#         self.tableArtworks.setRowCount(0)  # Clear table first

#         for row_index, art in enumerate(artworks):
#             self.tableArtworks.insertRow(row_index)

#             # ID
#             self.tableArtworks.setItem(row_index, 0, QtWidgets.QTableWidgetItem(str(art['artworkID'])))
#             # Artwork Name
#             self.tableArtworks.setItem(row_index, 1, QtWidgets.QTableWidgetItem(str(art['title'])))
#             # Category
#             self.tableArtworks.setItem(row_index, 2, QtWidgets.QTableWidgetItem(str(art['category'])))
#             # Description
#             self.tableArtworks.setItem(row_index, 3, QtWidgets.QTableWidgetItem(str(art['description'])))
#             # Status
#             status = art['status'] if art['status'] else 'Available'
#             self.tableArtworks.setItem(row_index, 4, QtWidgets.QTableWidgetItem(status))
#             # Price
#             self.tableArtworks.setItem(row_index, 5, QtWidgets.QTableWidgetItem(str(art['price'])))
#             # Image Thumbnail
#             image_label = QtWidgets.QLabel()
#             image_label.setScaledContents(True)
#             if art['imageLink'] and os.path.exists(art['imageLink']):
#                 pixmap = QPixmap(art['imageLink']).scaled(100, 100)
#                 image_label.setPixmap(pixmap)
#             else:
#                 image_label.setText("No Image")
#             self.tableArtworks.setCellWidget(row_index, 6, image_label)

#     def edit_selected_artwork(self):
#         art_id_text = self.lineEditArtworkID.text().strip()
#         if not art_id_text.isdigit():
#             QtWidgets.QMessageBox.warning(self, "Input Error", "Please enter a valid Artwork ID")
#             return

#         artwork_id = int(art_id_text)

#         # Open the edit artwork window
#         from edit_artwork import EditArtworkWindow  # make sure the path is correct
#         self.edit_window = EditArtworkWindow(self, self.artist_service, artwork_id)
#         self.edit_window.show()


#     def go_back(self):
#         self.close()
#         # self.controller.show_artist_menu()
#         self.controller.show()

from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox, QTableWidgetItem
from PyQt6.QtGui import QPixmap
import os
from artist_service import ArtistService  # Make sure this has get_artworks_by_artist()

class ViewArtworksWindow(QtWidgets.QMainWindow):
    def __init__(self, controller,artist_id, conn):
        super().__init__()
        uic.loadUi("ui/view_your_artwork.ui", self)  # Make sure UI matches columns

        self.controller = controller
        self.conn = conn
        self.artist_id = artist_id
        self.artist_service = ArtistService(self.conn,self.artist_id)

        self.load_artworks()

        # Connect buttons
        self.btnBack.clicked.connect(self.go_back)
        self.btnEdit.clicked.connect(self.edit_selected_artwork)

    def load_artworks(self):
        """Fetch artworks for the artist and populate table."""
        artworks = self.artist_service.get_artworks_by_artist()

        self.tableArtworks.setRowCount(0)
        for row_index, art in enumerate(artworks):
            self.tableArtworks.insertRow(row_index)
            self.tableArtworks.setItem(row_index, 0, QTableWidgetItem(str(art['artwork_id'])))
            self.tableArtworks.setItem(row_index, 1, QTableWidgetItem(str(art['title'])))
            self.tableArtworks.setItem(row_index, 2, QTableWidgetItem(str(art['category'])))
            self.tableArtworks.setItem(row_index, 3, QTableWidgetItem(str(art['description'])))
            self.tableArtworks.setItem(row_index, 4, QTableWidgetItem(str(art['status'])))
            self.tableArtworks.setItem(row_index, 5, QTableWidgetItem(str(art['price'])))

            # Optional: Show image thumbnail in 6th column
            if os.path.exists(art['imageLink']):
                pixmap = QPixmap(art['imageLink']).scaled(100, 100)
                label = QtWidgets.QLabel()
                label.setPixmap(pixmap)
                self.tableArtworks.setCellWidget(row_index, 6, label)
            else:
                self.tableArtworks.setItem(row_index, 6, QTableWidgetItem("No Image"))

    def go_back(self):
        """Return to artist menu."""
        self.close()
        # self.controller.artist_menu()  # Make sure ArtistController has this method
        self.controller.show()

    def edit_selected_artwork(self):
        """Open EditArtworkWindow for the artwork ID entered."""
        artwork_id_text = self.lineEditArtworkID.text().strip()
        if not artwork_id_text.isdigit():
            QMessageBox.warning(self, "Invalid ID", "Please enter a valid numeric Artwork ID.")
            return

        artwork_id = int(artwork_id_text)

        # Check if artwork belongs to this artist
        artwork_ids = [a['artwork_id'] for a in self.artist_service.get_artworks_by_artist()]
        if artwork_id not in artwork_ids:
            QMessageBox.warning(self, "Invalid ID", "Please enter a valid Artwork ID that belongs to you.")
            return

        # Open EditArtworkWindow
        from edit_artwork import EditArtworkWindow  # Import here to avoid circular import
        self.edit_window = EditArtworkWindow(self.controller, self.conn,self.artist_id, artwork_id)
        self.edit_window.show()
