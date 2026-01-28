from PyQt6 import uic, QtWidgets
from PyQt6.QtWidgets import QCheckBox, QMessageBox
from admin_service import AdminService

class EditExhibitionArtworkWindow(QtWidgets.QWidget):
    def __init__(self, controller, exhibition_id):
        super().__init__()
        uic.loadUi("ui/edit_exhibition_artwork_admin.ui", self)
        self.controller = controller
        self.admin_service = AdminService()
        self.exhibition_id = exhibition_id

        self.load_artworks()
        self.doneButton.clicked.connect(self.save_changes)
        self.backButton.clicked.connect(self.go_back)

    def load_artworks(self):
        try:
            # Clear existing rows
            self.artworksTable.setRowCount(0)

            all_artworks = self.admin_service.get_all_artworks()
            selected_artworks = self.admin_service.get_artworks_for_exhibition(self.exhibition_id)
            selected_ids = [a['artworkID'] for a in selected_artworks]  # match key from DB function

            for artwork in all_artworks:
                row_position = self.artworksTable.rowCount()
                self.artworksTable.insertRow(row_position)

                # Checkbox in first column
                cb = QCheckBox()
                if artwork['artworkID'] in selected_ids:
                    cb.setChecked(True)
                self.artworksTable.setCellWidget(row_position, 0, cb)

                # Artwork name in second column
                self.artworksTable.setItem(row_position, 1, QtWidgets.QTableWidgetItem(artwork['artworkName']))

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load artworks: {e}")
            print("Error loading artworks:", e)


    def save_changes(self):
        try:
            cursor=self.admin_service.conn.cursor()

            cursor.execute(
                "SELECT artwork_id FROM ExhibitionArtwork WHERE exhibition_id=?",
                (self.exhibition_id,)
            )
            current_artworks={row[0] for row in cursor.fetchall()}

            # Build mapping from artwork names to IDs
            all_artworks = self.admin_service.get_all_artworks()
            name_to_id = {a['artworkName']: a['artworkID'] for a in all_artworks}

            # Get selected artworks from the QTableWidget
            selected_artworks = set()
            for row in range(self.artworksTable.rowCount()):
                cb = self.artworksTable.cellWidget(row, 0)  # checkbox column
                if cb.isChecked():
                    artwork_name = self.artworksTable.item(row, 1).text()  # name column
                    if artwork_name in name_to_id:
                        selected_artworks.append(name_to_id[artwork_name])

            if selected_artworks==current_artworks:
                QMessageBox.information(self,"Info","No changes made to artworks!")
                self.close()
                self.controller.open_scheduled_exhibitions()


            # cursor.execute(
            #     "SELECT artwork_id FROM ExhibitionArtwork WHERE exhibition_id=?",
            #     (self.exhibition_id,)
            # )

            # current_artworks=[row[0] for row in cursor.fetchall()]

            # # Update only the artworks for the exhibition
            # self.admin_service.update_exhibition_artworks(
            #     self.exhibition_id, selected_artworks
            # )

            # for artwork_id in current_artworks:
            #     if artwork_id not in selected_artworks:
            #         cursor.execute(
            #             "UPDATE Artwork SET status=? WHERE artwork_id=?",
            #             ("Available", artwork_id)
            #         )
            
            # for artwork_id in selected_artworks:
            #     cursor.execute(
            #             "UPDATE Artwork SET status=? WHERE artwork_id=?",
            #             ("OnExhibition", artwork_id)
            #         )
                
            for artwork_id in selected_artworks-current_artworks:
                cursor.execute(
                    "INSERT INTO ExhibitionArtwork(exhibition_id, artowrk_id) VALUES (?,?)",
                    (self.exhibition_id, artwork_id)
                )

                cursor.execute(
                    "UPDATE Artwork SET status=? WHERE artwork_id=?",
                        ("OnExhibition", artwork_id)
                )

            self.admin_service.conn.commit()

            QMessageBox.information(self, "Success", "Artworks updated successfully!")
            self.close()
            self.controller.open_scheduled_exhibitions()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save artworks: {e}")
            print("Error saving exhibition:", e)

    def go_back(self):
        self.close()
        self.controller.open_scheduled_exhibitions()
