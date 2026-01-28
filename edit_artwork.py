# from PyQt6 import QtWidgets, uic
# from PyQt6.QtWidgets import QFileDialog, QMessageBox
# from PyQt6.QtGui import QPixmap
# import os
# from artist_service import ArtistService  # Your service that handles DB

# class EditArtworkWindow(QtWidgets.QMainWindow):
#     def __init__(self, conn, artwork_id):
#         super().__init__()
#         uic.loadUi("ui/edit_artwork.ui", self)  # Your UI file

#         self.conn = conn
#         self.cursor = self.conn.cursor()
#         self.artist_service = ArtistService(conn)
#         self.artwork_id = artwork_id

#         # Load artwork details
#         self.load_artwork_details()

#         # Button connections
#         self.btnBrowse.clicked.connect(self.browse_image)
#         self.btnDone.clicked.connect(self.save_changes)
#         self.btnDelete.clicked.connect(self.delete_artwork)
#         self.btnBack.clicked.connect(self.go_back)

#     def load_artwork_details(self):
#         """Fetch the artwork details from DB and populate UI"""
#         try:
#             art = self.artist_service.get_artwork_by_id(self.artwork_id)
#             if not art:
#                 QMessageBox.critical(self, "Error", "Artwork not found")
#                 self.close()
#                 return

#             self.lineEditTitle.setText(art['title'])
#             self.textEditDescription.setText(art['description'])
#             self.lineEditCategory.setText(art['category'])
#             self.lineEditPrice.setValue(float(art['price']))
#             self.lineEditImages.setText(art['imageLink'] if art['imageLink'] else "")

#             # Show image preview if exists
#             if art['imageLink'] and os.path.exists(art['imageLink']):
#                 pixmap = QPixmap(art['imageLink']).scaled(150, 150)
#                 self.labelImagePreview.setPixmap(pixmap)
#                 self.lineEditImagePath.setText(art['imageLink'])
#             else:
#                 self.labelImagePreview.setText("No Image")

#         except Exception as e:
#             QMessageBox.critical(self, "Error", f"Failed to load artwork: {e}")

#     def browse_image(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self,
#             "Select Artwork Image",
#             "",
#             "Images (*.png *.jpg *.jpeg)"
#         )
#         if file_path:
#             self.lineEditImages.setText(file_path)
#             pixmap = QPixmap(file_path).scaled(150, 150)
#             self.labelImagePreview.setPixmap(pixmap)

#     def save_changes(self):
#         """Update artwork details in DB"""
#         title = self.lineEditTitle.text().strip()
#         description = self.textEditDescription.toPlainText().strip()
#         category = self.lineEditCategory.text().strip()
#         price = self.lineEditPrice.value()
#         image_path = self.lineEditImages.text().strip()

#         if not title or not description or not category or not image_path:
#             QMessageBox.warning(self, "Input Error", "All fields are required")
#             return

#         if not os.path.exists(image_path):
#             QMessageBox.warning(self, "File Error", "Selected image does not exist")
#             return

#         try:
#             self.artist_service.update_artwork(
#                 self.artwork_id, title, description, category, price, image_path
#             )
#             QMessageBox.information(self, "Success", "Artwork updated successfully!")
#             self.close()
#         except Exception as e:
#             QMessageBox.critical(self, "Database Error", str(e))

#     def delete_artwork(self):
#         reply = QMessageBox.question(
#             self, "Confirm Delete", "Are you sure you want to delete this artwork?",
#             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
#         )
#         if reply == QMessageBox.StandardButton.Yes:
#             try:
#                 self.artist_service.delete_artwork(self.artwork_id)
#                 QMessageBox.information(self, "Deleted", "Artwork deleted successfully!")
#                 self.go_back()
#             except Exception as e:
#                 QMessageBox.critical(self, "Database Error", str(e))

#     def go_back(self):
#         self.close()
#         self.controller.open_artist_menu()

from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QFileDialog, QMessageBox
from PyQt6.QtGui import QPixmap
import os
from artist_service import ArtistService  # Your service that handles DB

# class EditArtworkWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller, conn, artwork_id):
#         super().__init__()
#         uic.loadUi("ui/edit_artwork.ui", self)  # Your UI file

#         self.controller = controller
#         self.conn = conn
#         self.cursor = self.conn.cursor()
#         self.artist_service = ArtistService(conn)
#         self.artwork_id = artwork_id

#         # Load artwork details
#         self.load_artwork_details()

#         # Button connections
#         self.btnBrowse.clicked.connect(self.browse_image)
#         self.btnDone.clicked.connect(self.save_changes)
#         self.btnDelete.clicked.connect(self.delete_artwork)
#         self.btnBack.clicked.connect(self.go_back)

#     def load_artwork_details(self):
#         """Fetch the artwork details from DB and populate UI"""
#         try:
#             art = self.artist_service.get_artwork_by_id(self.artwork_id)
#             if not art:
#                 QMessageBox.critical(self, "Error", "Artwork not found")
#                 self.close()
#                 return

#             self.lineEditTitle.setText(art['title'])
#             self.textEditDescription.setText(art['description'])
#             self.lineEditCategory.setText(art['category'])
#             self.lineEditPrice.setValue(float(art['price']))
#             self.lineEditImages.setText(art['imageLink'] if art['imageLink'] else "")

#             # Show image preview if exists
#             if art['imageLink'] and os.path.exists(art['imageLink']):
#                 pixmap = QPixmap(art['imageLink']).scaled(150, 150)
#                 self.labelImagePreview.setPixmap(pixmap)
#             else:
#                 self.labelImagePreview.setText("No Image")

#         except Exception as e:
#             QMessageBox.critical(self, "Error", f"Failed to load artwork: {e}")

#     def browse_image(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self,
#             "Select Artwork Image",
#             "",
#             "Images (*.png *.jpg *.jpeg)"
#         )
#         if file_path:
#             self.lineEditImages.setText(file_path)
#             pixmap = QPixmap(file_path).scaled(150, 150)
#             self.labelImagePreview.setPixmap(pixmap)

#     def save_changes(self):
#         """Update artwork details in DB"""
#         title = self.lineEditTitle.text().strip()
#         description = self.textEditDescription.toPlainText().strip()
#         category = self.lineEditCategory.text().strip()
#         price = self.lineEditPrice.value()
#         image_path = self.lineEditImages.text().strip()

#         if not title or not description or not category or not image_path:
#             QMessageBox.warning(self, "Input Error", "All fields are required")
#             return

#         if not os.path.exists(image_path):
#             QMessageBox.warning(self, "File Error", "Selected image does not exist")
#             return

#         try:
#             self.artist_service.update_artwork(
#                 self.artwork_id, title, description, category, price, image_path
#             )
#             QMessageBox.information(self, "Success", "Artwork updated successfully!")
#             self.close()
#             self.controller.show_artist_menu()
#         except Exception as e:
#             QMessageBox.critical(self, "Database Error", str(e))

#     def delete_artwork(self):
#         reply = QMessageBox.question(
#             self, "Confirm Delete", "Are you sure you want to delete this artwork?",
#             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
#         )
#         if reply == QMessageBox.StandardButton.Yes:
#             try:
#                 self.artist_service.delete_artwork(self.artwork_id)
#                 QMessageBox.information(self, "Deleted", "Artwork deleted successfully!")
#                 self.go_back()
#             except Exception as e:
#                 QMessageBox.critical(self, "Database Error", str(e))

#     def go_back(self):
#         self.close()
#         self.controller.show_artist_menu()


from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QFileDialog, QMessageBox
from PyQt6.QtGui import QPixmap
import os
from artist_service import ArtistService  # Your service handling DB

class EditArtworkWindow(QtWidgets.QMainWindow):
    def __init__(self, controller, conn,artist_id, artwork_id):
        super().__init__()
        uic.loadUi("ui/edit_artwork.ui", self)  # Load your UI file

        self.controller = controller
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.artist_id = artist_id
        self.artist_service = ArtistService(conn,artist_id)
        self.artwork_id = artwork_id

        # Load existing artwork info
        self.load_artwork_details()

        # Button connections
        self.btnBrowse.clicked.connect(self.browse_image)
        self.btnDone.clicked.connect(self.save_changes)
        self.btnDelete.clicked.connect(self.delete_artwork)
        self.btnBack.clicked.connect(self.go_back)

    # ---------------- LOAD ORIGINAL ARTWORK ----------------
    def load_artwork_details(self):
        try:
            art = self.artist_service.get_artwork_by_id(self.artwork_id)
            if not art:
                QMessageBox.critical(self, "Error", "Artwork not found")
                self.close()
                return

            self.lineEditTitle.setText(art['title'])
            self.lineEditDescription.setText(art['description'])
            self.lineEditCategory.setText(art['category'])
            # self.lineEditPrice.setText(float(art['price']) if art['price'] else 0)
            self.lineEditPrice.setText(str(art['price'] if art['price'] else 0))
            self.lineEditImages.setText(art['imageLink'] if art['imageLink'] else "")

            # Image preview
            # if art['imageLink'] and os.path.exists(art['imageLink']):
            #     pixmap = QPixmap(art['imageLink']).scaled(150, 150)
            #     self.imagePreviewLabel.setPixmap(pixmap)
            # else:
            #     self.imagePreviewLabel.setText("No Image")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load artwork: {e}")

    # ---------------- BROWSE IMAGE ----------------
    def browse_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Artwork Image", "", "Images (*.png *.jpg *.jpeg)"
        )
        if file_path:
            self.lineEditImages.setText(file_path)

    # ---------------- SAVE CHANGES ----------------
    def save_changes(self):
        title = self.lineEditTitle.text().strip()
        description = self.lineEditDescription.text().strip()
        category = self.lineEditCategory.text().strip()
        price_text = self.lineEditPrice.text().strip()
        price = float(price_text) if price_text else 0
        image_path = self.lineEditImages.text().strip()

        if not title or not description or not category or not image_path:
            QMessageBox.warning(self, "Input Error", "All fields are required")
            return

        if not os.path.exists(image_path):
            QMessageBox.warning(self, "File Error", "Selected image does not exist")
            return

        try:
            self.artist_service.update_artwork(
                self.artwork_id, title, description, category, price, image_path
            )
            QMessageBox.information(self, "Success", "Artwork updated successfully!")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))

    # ---------------- DELETE ARTWORK ----------------
    def delete_artwork(self):
        reply = QMessageBox.question(
            self, "Confirm Delete", "Are you sure you want to delete this artwork?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            try:
                self.artist_service.delete_artwork(self.artwork_id)
                QMessageBox.information(self, "Deleted", "Artwork deleted successfully!")
                self.go_back()
            except Exception as e:
                QMessageBox.critical(self, "Database Error", str(e))

    # ---------------- GO BACK ----------------
    def go_back(self):
        self.close()
        self.controller.view_artworks_ui()  # Opens the artist's artwork list
