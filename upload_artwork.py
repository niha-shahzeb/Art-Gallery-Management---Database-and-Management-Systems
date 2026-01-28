# # from PyQt6 import QtWidgets, uic
# # from PyQt6.QtWidgets import QFileDialog, QMessageBox
# # from PyQt6.QtGui import QPixmap
# # import os


# # class AdminUploadArtworkWindow(QtWidgets.QMainWindow):
# #     def __init__(self, controller, admin_id, conn):
# #         super().__init__()
# #         uic.loadUi("ui/upload_artwork.ui", self)

# #         self.controller = controller
# #         self.admin_id = admin_id
# #         self.conn = conn
# #         self.cursor = self.conn.cursor()

# #         # Button connections
# #         self.browseButton.clicked.connect(self.browse_image)
# #         self.btnDone.clicked.connect(self.upload_artwork)
# #         self.btnCancel.clicked.connect(self.go_back)

# #     # ---------------- IMAGE BROWSE ----------------
# #     def browse_image(self):
# #         file_path, _ = QFileDialog.getOpenFileName(
# #             self,
# #             "Select Artwork Image",
# #             "",
# #             "Images (*.png *.jpg *.jpeg)"
# #         )

# #         if file_path:
# #             self.lineEditImages.setText(file_path)

# #             # # Preview image
# #             # if hasattr(self, "imagePreviewLabel"):
# #             #     pixmap = QPixmap(file_path)
# #             #     self.imagePreviewLabel.setPixmap(
# #             #         pixmap.scaled(
# #             #             self.imagePreviewLabel.width(),
# #             #             self.imagePreviewLabel.height()
# #             #         )
# #             #     )

# #     # ---------------- UPLOAD ARTWORK ----------------
# #     def upload_artwork(self):
# #         title = self.lineEditTitle.text().strip()
# #         description = self.lineEditDescription.toPlainText().strip()
# #         image_path = self.lineEditImages.text().strip()
# #         category=self.lineEditCategory.text().strip()
# #         price_text=self.lineEditPrice.text.strp()

# #         if not title or not description or not category or not price_text or not image_path:
# #             QMessageBox.warning(self, "Input Error", "All fields are required.")
# #             return

# #         try:
# #             price = float(price_text)
# #         except ValueError:
# #             QMessageBox.warning(self, "Input Error", "Price must be a number.")
# #             return

# #         if not os.path.exists(image_path):
# #             QMessageBox.warning(self, "File Error", "Selected image does not exist.")
# #             return


# #         try:
# #             self.cursor.execute("""
# #                 INSERT INTO Artwork (artist_id, title, description, category, price, imageLink, status)
# #                 VALUES (?, ?, ?, ?, ?, ?, ?)
# #             """, (
# #                 self.artist_id,
# #                 title,
# #                 description,
# #                 category,
# #                 price,
# #                 image_path,
# #                 "Pending"  # or default status
# #             ))
# #             self.conn.commit()


# #             QMessageBox.information(self, "Success", "Artwork uploaded successfully!")
# #             self.go_back()

# #         except Exception as e:
# #             QMessageBox.critical(self, "Database Error", str(e))

# #     # ---------------- GO BACK ----------------
# #     def go_back(self):
# #         self.close()
# #         self.controller.open_admin_menu()

# from PyQt6 import QtWidgets, uic
# from PyQt6.QtWidgets import QFileDialog, QMessageBox
# from PyQt6.QtGui import QPixmap
# import os


# class AdminUploadArtworkWindow(QtWidgets.QMainWindow):
#     def __init__(self, controller, admin_id, conn):
#         super().__init__()
#         uic.loadUi("ui/upload_artwork.ui", self)

#         self.controller = controller
#         self.admin_id = admin_id  # Admin who uploads
#         self.conn = conn
#         self.cursor = self.conn.cursor()

#         # Button connections
#         self.browseButton.clicked.connect(self.browse_image)
#         self.btnDone.clicked.connect(self.upload_artwork)
#         self.btnCancel.clicked.connect(self.go_back)

#     # ---------------- IMAGE BROWSE ----------------
#     def browse_image(self):
#         file_path, _ = QFileDialog.getOpenFileName(
#             self,
#             "Select Artwork Image",
#             "",
#             "Images (*.png *.jpg *.jpeg *.bmp)"
#         )

#         if file_path:
#             self.lineEditImages.setText(file_path)

#             # Optional: preview if you add QLabel in UI
#             # if hasattr(self, "imagePreviewLabel"):
#             #     pixmap = QPixmap(file_path)
#             #     self.imagePreviewLabel.setPixmap(
#             #         pixmap.scaled(
#             #             self.imagePreviewLabel.width(),
#             #             self.imagePreviewLabel.height()
#             #         )
#             #     )

#     # ---------------- UPLOAD ARTWORK ----------------
#     def upload_artwork(self):
#         title = self.lineEditTitle.text().strip()
#         description = self.lineEditDescription.toPlainText().strip()
#         category = self.lineEditCategory.text().strip()
#         price_text = self.lineEditPrice.text().strip()
#         image_path = self.lineEditImages.text().strip()

#         if not title or not description or not category or not price_text or not image_path:
#             QMessageBox.warning(self, "Input Error", "All fields are required.")
#             return

#         # Validate price
#         try:
#             price = float(price_text)
#         except ValueError:
#             QMessageBox.warning(self, "Input Error", "Price must be a number.")
#             return

#         # Check image file exists
#         if not os.path.exists(image_path):
#             QMessageBox.warning(self, "File Error", "Selected image does not exist.")
#             return

#         # Insert into DB
#         try:
#             self.cursor.execute("""
#                 INSERT INTO Artwork (artist_id, title, description, category, price, imageLink, status)
#                 VALUES (?, ?, ?, ?, ?, ?, ?)
#             """, (
#                 None,  # or specify admin_id if you want to track who uploaded
#                 title,
#                 description,
#                 category,
#                 price,
#                 image_path,
#                 "Pending"  # default status
#             ))
#             self.conn.commit()

#             QMessageBox.information(self, "Success", "Artwork uploaded successfully!")
#             self.go_back()

#         except Exception as e:
#             QMessageBox.critical(self, "Database Error", str(e))

#     # ---------------- GO BACK ----------------
#     def go_back(self):
#         self.close()
#         self.controller.open_admin_menu()


from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QFileDialog, QMessageBox
import os

class UploadArtworkWindow(QtWidgets.QMainWindow):
    def __init__(self, artist_id, conn):
        super().__init__()
        self.artist_id = artist_id
        self.conn = conn
        self.cursor = self.conn.cursor()

        # Load upload artwork UI
        uic.loadUi("ui/upload_artwork.ui", self)

        # Connect buttons
        self.browseButton.clicked.connect(self.browse_image)
        self.btnDone.clicked.connect(self.upload_artwork)
        self.btnCancel.clicked.connect(self.close)

    # ---------------- IMAGE BROWSE ----------------
    def browse_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Artwork Image",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp)"
        )

        if file_path:
            self.lineEditImages.setText(file_path)

    # ---------------- UPLOAD ARTWORK ----------------
    def upload_artwork(self):
        title = self.lineEditTitle.text().strip()
        description = self.lineEditDescription.text().strip()
        category = self.lineEditCategory.text().strip()
        price_text = self.lineEditPrice.text().strip()
        image_path = self.lineEditImages.text().strip()

        if not title or not description or not category or not price_text or not image_path:
            QMessageBox.warning(self, "Input Error", "All fields are required.")
            return

        try:
            price = float(price_text)
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Price must be a number.")
            return

        if not os.path.exists(image_path):
            QMessageBox.warning(self, "File Error", "Selected image does not exist.")
            return

        try:
            self.cursor.execute("""
                INSERT INTO Artwork (artist_id, title, description, category, price, imageLink, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                self.artist_id,
                title,
                description,
                category,
                price,
                image_path,
                "Available"
            ))
            self.conn.commit()

            QMessageBox.information(self, "Success", "Artwork uploaded successfully!")
            self.close()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", str(e))
