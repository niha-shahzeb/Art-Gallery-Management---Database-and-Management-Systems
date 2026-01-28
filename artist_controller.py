# from PyQt6 import QtWidgets, uic
# from artist_service import ArtistService

# class ArtistController(QtWidgets.QMainWindow):
#     def __init__(self, artist_id, conn):
#         super().__init__()
#         self.artist_id = artist_id
#         self.conn = conn
#         self.artist_service = ArtistService(conn)

#         # Load artist menu UI
#         uic.loadUi("ui/artist_menu.ui", self)

#         # Connect buttons
#         self.btnUploadArtwork.clicked.connect(self.upload_artwork_ui)
#         self.btnViewYourArtwork.clicked.connect(self.view_artworks_ui)
#         self.btnViewExhibition.clicked.connect(self.view_exhibitions_ui)

#         self.show()

#     def upload_artwork_ui(self):
#         title = self.lineEditTitle.text()
#         description = self.lineEditDescription.text()
#         image_path = self.lineEditImages.text()

#         if not title or not description or not image_path:
#             QtWidgets.QMessageBox.warning(self, "Error", "All fields are required.")
#             return

#         success = self.artist_service.upload_artwork(self.artist_id, title, description, image_path)
#         if success:
#             QtWidgets.QMessageBox.information(self, "Success", "Artwork uploaded!")
#         else:
#             QtWidgets.QMessageBox.critical(self, "Error", "Failed to upload artwork.")

#     def view_artworks_ui(self):
#         artworks = self.artist_service.get_artworks(self.artist_id)
#         # Populate your table or UI widget
#         print(artworks)

#     def view_exhibitions_ui(self):
#         exhibitions = self.artist_service.get_exhibitions()
#         # Populate your table or UI widget
#         print(exhibitions)

from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QMessageBox
from upload_artwork import UploadArtworkWindow  # Separate upload window
from view_artworks import ViewArtworksWindow
from artist_service import ArtistService
import os    
from PyQt6 import QtWidgets
from PyQt6.QtGui import QPixmap

class ArtistController(QtWidgets.QMainWindow):
    def __init__(self, conn, artist_id):
        super().__init__()
        self.artist_id = artist_id
        self.conn = conn

        # new line adding for view artowrks
        self.artist_service = ArtistService(self.conn, self.artist_id)

        # Load artist menu UI
        uic.loadUi("ui/artist_menu.ui", self)

        # Connect buttons
        self.btnUploadArtwork.clicked.connect(self.open_upload_artwork)
        self.btnViewYourArtwork.clicked.connect(self.view_artworks_ui)
        self.btnViewExhibition.clicked.connect(self.view_exhibitions_ui)

    # ---------------- OPEN UPLOAD ARTWORK ----------------
    def open_upload_artwork(self):
        self.upload_window = UploadArtworkWindow(self.artist_id, self.conn)
        self.upload_window.show()

    # ---------------- PLACEHOLDER METHODS ----------------
    def view_artworks_ui(self):
        self.view_window = ViewArtworksWindow(self,self.artist_id,self.conn)
        self.view_window.show()
        self.hide()
        # QMessageBox.information(self, "Info", "View your artworks clicked!")

    def view_exhibitions_ui(self):
        from view_exhibitions import ViewExhibitionsWindow
        self.exhibition_window = ViewExhibitionsWindow(self, self.artist_id,self.conn)
        self.exhibition_window.show()
        self.hide()



    # def view_artworks_ui(self):
    #     artworks = self.artist_service.get_artworks_by_artist(self.artist_id)

    #     self.artworksTable.setRowCount(0)  # clear existing rows

    #     for row_num, art in enumerate(artworks):
    #         self.artworksTable.insertRow(row_num)

    #         # ID
    #         self.artworksTable.setItem(row_num, 0, QtWidgets.QTableWidgetItem(str(art['artworkID'])))
    #         # Artwork Name
    #         self.artworksTable.setItem(row_num, 1, QtWidgets.QTableWidgetItem(art['title']))
    #         # Category
    #         self.artworksTable.setItem(row_num, 2, QtWidgets.QTableWidgetItem(art['category']))
    #         # Description
    #         self.artworksTable.setItem(row_num, 3, QtWidgets.QTableWidgetItem(art['description']))
    #         # Status
    #         status = art['status'] if art['status'] else 'Available'
    #         self.artworksTable.setItem(row_num, 4, QtWidgets.QTableWidgetItem(status))
    #         # Price
    #         self.artworksTable.setItem(row_num, 5, QtWidgets.QTableWidgetItem(str(art['price'])))

    #         # Image
    #         image_label = QtWidgets.QLabel()
    #         image_label.setScaledContents(True)
    #         if art['imageLink'] and os.path.exists(art['imageLink']):
    #             pixmap = QPixmap(art['imageLink'])
    #             image_label.setPixmap(pixmap.scaled(100, 100))  # scale to fit cell
    #         self.artworksTable.setCellWidget(row_num, 6, image_label)

    def show_artist_menu(self):
        self.show()