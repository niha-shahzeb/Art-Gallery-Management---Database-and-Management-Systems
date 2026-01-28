from PyQt6 import uic, QtWidgets, QtCore
from PyQt6.QtWidgets import QTableWidgetItem, QCheckBox, QWidget, QHBoxLayout, QMessageBox
from admin_service import AdminService

class AssignArtworkWindow(QtWidgets.QWidget):
    def __init__(self, controller, exhibition_id, admin_id):
        super().__init__()
        uic.loadUi("ui/schedule_exhibition_artwork_admin.ui", self)  

        self.exhibition_id = exhibition_id
        self.admin_id = admin_id
        self.controller = controller
        self.admin_service = AdminService()

        self.populate_artworks_table()

        self.backButton.clicked.connect(self.go_back)
        self.createButton.clicked.connect(self.assign_selected_artworks)

    def populate_artworks_table(self):
        """Load all artworks into the table with checkboxes"""
        artworks = self.get_all_artworks() 

        self.artworksTable.setRowCount(len(artworks))
        for row, art in enumerate(artworks):
            checkbox = QCheckBox()
            widget = QWidget()
            layout = QHBoxLayout(widget)
            layout.addWidget(checkbox)
            layout.setAlignment(checkbox, QtCore.Qt.AlignmentFlag.AlignCenter)
            layout.setContentsMargins(0,0,0,0)
            self.artworksTable.setCellWidget(row, 0, widget)

            self.artworksTable.setItem(row, 1, QTableWidgetItem(art['title']))
            self.artworksTable.setItem(row, 2, QTableWidgetItem(art['artistName']))
            self.artworksTable.setItem(row, 3, QTableWidgetItem(art['category']))
            self.artworksTable.setItem(row, 4, QTableWidgetItem(str(art['artwork_id'])))
            self.artworksTable.setItem(row, 5, QTableWidgetItem(art.get('status', 'Available')))

    def get_all_artworks(self):
        """Fetch artworks from DB"""
        try:
            cursor = self.admin_service.conn.cursor()
            cursor.execute("SELECT artwork_id, title, artist_id, category FROM artwork WHERE status=?", ("Available",))
            rows = cursor.fetchall()
            artworks = []
            for r in rows:
                cursor.execute("SELECT firstname, lastname FROM artists WHERE artist_id = ?", r[2])
                artist = cursor.fetchone()
                artist_name = f"{artist[0]} {artist[1]}"
                artworks.append({
                    "artwork_id": r[0],
                    "title": r[1],
                    "artistName": artist_name,
                    "category": r[3]
                })
            return artworks
        except Exception as e:
            print("DB Error:", e)
            return []

    def assign_selected_artworks(self):
        """Assign only checked artworks to exhibition"""
        rows = self.artworksTable.rowCount()
        assigned_count = 0

        for row in range(rows):
            widget = self.artworksTable.cellWidget(row, 0)
            checkbox = widget.layout().itemAt(0).widget()
            if checkbox.isChecked():
                artwork_id = int(self.artworksTable.item(row, 4).text())
                success = self.admin_service.assign_artwork_to_exhibition(
                    self.exhibition_id, artwork_id
                )
                if success:
                    cursor=self.admin_service.conn.cursor()
                    cursor.execute(
                        "UPDATE Artwork SET status=? WHERE artwork_id=?",("OnExhibition",artwork_id)
                    )
                    self.admin_service.conn.commit()
                    assigned_count += 1
        
        if assigned_count ==0:
            QMessageBox.warning(self, 
                                "No Artwork Selected!", "Please Select at least one Artwork!")
            return

        QMessageBox.information(self, "Assigned", f"{assigned_count} artworks assigned successfully!")
        self.go_back()

    def go_back(self):
        self.close()  
        self.controller.open_admin_menu()  
