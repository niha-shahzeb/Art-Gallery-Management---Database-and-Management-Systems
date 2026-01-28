# artistflow.py
# PyQt6 flow for artist: login -> artist menu -> upload / view / edit artwork
# and view exhibitions + artworks in exhibitions.

import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QMessageBox,
    QTableWidgetItem,
)


# ------------------------- Data / Controller ------------------------- #

class AppController:
    """
    Central controller that owns all windows and in-memory data.
    """

    def __init__(self):
        # ----- simple in-memory "database" -----
        self.artworks = []       # list of dicts
        self.next_artwork_id = 1

        # two demo exhibitions so the View buttons have something to show
        self.exhibitions = [
            {
                "id": 1,
                "name": "Summer Colors",
                "location": "Main Hall",
                "start_date": "2025-01-10",
                "end_date": "2025-01-25",
                "theme": "Abstract",
                "ticket_price": "500",
                "artworks": [],   # list of artwork IDs
            },
            {
                "id": 2,
                "name": "Modern Lines",
                "location": "Gallery B",
                "start_date": "2025-02-01",
                "end_date": "2025-02-15",
                "theme": "Modern",
                "ticket_price": "700",
                "artworks": [],
            },
        ]
        self.current_exhibition_id = None
        self.current_edit_artwork_id = None

        # ----- windows -----
        self.login_window = LoginWindow(self)
        self.artist_menu_window = ArtistMenuWindow(self)
        self.upload_artwork_window = UploadArtworkWindow(self)
        self.view_your_artworks_window = ViewYourArtworksWindow(self)
        self.edit_artwork_window = EditArtworkWindow(self)
        self.artist_view_exhibitions_window = ArtistViewExhibitionsWindow(self)
        self.view_exhibition_artworks_window = ViewExhibitionArtworksWindow(self)

        self.all_windows = [
            self.login_window,
            self.artist_menu_window,
            self.upload_artwork_window,
            self.view_your_artworks_window,
            self.edit_artwork_window,
            self.artist_view_exhibitions_window,
            self.view_exhibition_artworks_window,
        ]

    # ---- helpers ---- #

    def _show_only(self, window):
        for w in self.all_windows:
            w.hide()
        window.show()

    # ---- navigation used by windows ---- #

    def show_login(self):
        self._show_only(self.login_window)

    def show_artist_menu(self):
        self._show_only(self.artist_menu_window)

    def show_upload_artwork(self):
        # clear form each time
        self.upload_artwork_window.clear_fields()
        self._show_only(self.upload_artwork_window)

    def show_view_your_artworks(self):
        self.view_your_artworks_window.refresh_table()
        self._show_only(self.view_your_artworks_window)

    def start_edit_artwork(self, artwork_id: int):
        art = self._find_artwork_by_id(artwork_id)
        if art is None:
            QMessageBox.warning(
                self.view_your_artworks_window,
                "Not found",
                f"No artwork with ID {artwork_id} was found.",
            )
            return
        self.current_edit_artwork_id = artwork_id
        self.edit_artwork_window.load_artwork(art)
        self._show_only(self.edit_artwork_window)

    def show_artist_view_exhibitions(self):
        self.artist_view_exhibitions_window.refresh_table()
        self._show_only(self.artist_view_exhibitions_window)

    def show_exhibition_artworks(self, exhibition_id: int):
        ex = self._find_exhibition_by_id(exhibition_id)
        if ex is None:
            QMessageBox.warning(
                self.artist_view_exhibitions_window,
                "Not found",
                f"No exhibition with ID {exhibition_id} was found.",
            )
            return
        self.current_exhibition_id = exhibition_id
        self.view_exhibition_artworks_window.load_for_exhibition(ex)
        self._show_only(self.view_exhibition_artworks_window)

    # ---- data operations ---- #

    def _find_artwork_by_id(self, art_id: int):
        for a in self.artworks:
            if a["id"] == art_id:
                return a
        return None

    def _find_exhibition_by_id(self, ex_id: int):
        for e in self.exhibitions:
            if e["id"] == ex_id:
                return e
        return None

    def add_artwork(
        self, title, description, category, price, images, date_creation
    ):
        art = {
            "id": self.next_artwork_id,
            "title": title,
            "description": description,
            "category": category,
            "price": price,
            "images": images,
            "date_creation": date_creation,
            "status": "Available",
        }
        self.artworks.append(art)
        self.next_artwork_id += 1

        # OPTIONAL: also add to first exhibition so the demo table isn't empty
        if self.exhibitions:
            self.exhibitions[0]["artworks"].append(art["id"])

    def update_current_artwork(self, title, description, category,
                               price, images, date_creation):
        art = self._find_artwork_by_id(self.current_edit_artwork_id)
        if art is None:
            return
        art["title"] = title
        art["description"] = description
        art["category"] = category
        art["price"] = price
        art["images"] = images
        art["date_creation"] = date_creation

    def delete_current_artwork(self):
        art_id = self.current_edit_artwork_id
        if art_id is None:
            return
        # remove from artworks list
        self.artworks = [a for a in self.artworks if a["id"] != art_id]
        # also remove from exhibitions
        for ex in self.exhibitions:
            ex["artworks"] = [i for i in ex["artworks"] if i != art_id]
        self.current_edit_artwork_id = None


# ------------------------- Window classes ------------------------- #

class LoginWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("login.ui", self)
        self.controller = controller

        self.buttonLogin.clicked.connect(self.handle_login)

    def handle_login(self):
        email = self.lineEditEmail.text().strip()
        pwd = self.lineEditPassword.text().strip()

        if not email or not pwd:
            QMessageBox.warning(self, "Missing data",
                                "Please enter both email and password.")
            return

        # For now we don't check real DB; any non-empty credentials are accepted
        self.controller.show_artist_menu()


class ArtistMenuWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("artist_menu.ui", self)
        self.controller = controller

        self.btnUploadArtwork.clicked.connect(
            self.controller.show_upload_artwork
        )
        self.btnViewYourArtwork.clicked.connect(
            self.controller.show_view_your_artworks
        )
        self.btnViewExhibition.clicked.connect(
            self.controller.show_artist_view_exhibitions
        )


class UploadArtworkWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("upload_artwork.ui", self)
        self.controller = controller

        self.btnCancel.clicked.connect(self.controller.show_artist_menu)
        self.btnDone.clicked.connect(self.handle_done)

    def clear_fields(self):
        self.lineEditTitle.clear()
        self.lineEditDescription.clear()
        self.lineEditCategory.clear()
        self.lineEditPrice.clear()
        self.lineEditImages.clear()
        self.lineEditDateCreation.clear()

    def handle_done(self):
        title = self.lineEditTitle.text().strip()
        description = self.lineEditDescription.text().strip()
        category = self.lineEditCategory.text().strip()
        price = self.lineEditPrice.text().strip()
        images = self.lineEditImages.text().strip()
        date_creation = self.lineEditDateCreation.text().strip()

        if not title:
            QMessageBox.warning(self, "Missing data",
                                "Title is required.")
            return

        self.controller.add_artwork(
            title, description, category, price, images, date_creation
        )

        QMessageBox.information(
            self, "Saved", "Artwork uploaded successfully."
        )
        self.controller.show_artist_menu()


class ViewYourArtworksWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("view_your_artwork.ui", self)
        self.controller = controller

        # make line edit nicer
        self.lineEditArtworkId.setPlaceholderText("WRITE ARTWORK ID TO EDIT")
        self.lineEditArtworkId.clear()

        self.btnBack.clicked.connect(self.controller.show_artist_menu)
        self.btnEdit.clicked.connect(self.handle_edit)

        # Optional: disable editing cells directly
        self.tableArtworks.setEditTriggers(
            QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers
        )

    def refresh_table(self):
        table = self.tableArtworks
        artworks = self.controller.artworks
        table.setRowCount(len(artworks))

        for row, art in enumerate(artworks):
            values = [
                str(art["id"]),
                art["title"],
                art["category"],
                art["description"],
                art["date_creation"],
                art["status"],
                art["price"],
            ]
            for col, val in enumerate(values):
                table.setItem(row, col, QTableWidgetItem(val))

    def handle_edit(self):
        text = self.lineEditArtworkId.text().strip()
        if not text.isdigit():
            QMessageBox.warning(
                self, "Invalid ID",
                "Please enter a numeric artwork ID."
            )
            return
        art_id = int(text)
        self.controller.start_edit_artwork(art_id)


class EditArtworkWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("edit_artwork.ui", self)
        self.controller = controller

        self.btnBack.clicked.connect(self.go_back_without_changes)
        self.btnDone.clicked.connect(self.save_and_back)
        self.btnDelete.clicked.connect(self.delete_and_back)

    def load_artwork(self, art: dict):
        self.lineEditTitle.setText(art["title"])
        self.lineEditDescription.setText(art["description"])
        self.lineEditCategory.setText(art["category"])
        self.lineEditPrice.setText(art["price"])
        self.lineEditImages.setText(art["images"])
        self.lineEditDateCreation.setText(art["date_creation"])

    def go_back_without_changes(self):
        self.controller.show_view_your_artworks()

    def save_and_back(self):
        self.controller.update_current_artwork(
            self.lineEditTitle.text().strip(),
            self.lineEditDescription.text().strip(),
            self.lineEditCategory.text().strip(),
            self.lineEditPrice.text().strip(),
            self.lineEditImages.text().strip(),
            self.lineEditDateCreation.text().strip(),
        )
        QMessageBox.information(self, "Updated", "Artwork updated.")
        self.controller.show_view_your_artworks()

    def delete_and_back(self):
        reply = QMessageBox.question(
            self,
            "Delete",
            "Are you sure you want to delete this artwork?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.controller.delete_current_artwork()
            QMessageBox.information(self, "Deleted", "Artwork deleted.")
            self.controller.show_view_your_artworks()


class ArtistViewExhibitionsWindow(QMainWindow):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("artist_view_exhibitions.ui", self)
        self.controller = controller

        self.btnBack.clicked.connect(self.controller.show_artist_menu)

        self.tableExhibitions.setEditTriggers(
            QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers
        )
        # ensure we have 8 columns (7 data + 1 for the button)
        self.tableExhibitions.setColumnCount(8)

    def refresh_table(self):
        table = self.tableExhibitions
        exs = self.controller.exhibitions
        table.setRowCount(len(exs))

        headers = [
            "ID",
            "Name",
            "Location",
            "Start Date",
            "End Date",
            "Theme",
            "Ticket Price",
            "",
        ]
        table.setHorizontalHeaderLabels(headers)

        for row, ex in enumerate(exs):
            values = [
                str(ex["id"]),
                ex["name"],
                ex["location"],
                ex["start_date"],
                ex["end_date"],
                ex["theme"],
                ex["ticket_price"],
            ]

            # put the data in the first 7 columns
            for col, val in enumerate(values):
                table.setItem(row, col, QTableWidgetItem(val))

            # small VIEW button in last column
            btn = QtWidgets.QPushButton("View")
            btn.setFixedWidth(60)
            btn.setStyleSheet(
                "QPushButton {"
                " background-color: #F07A2C;"
                " color: white;"
                " border: none;"
                " font-size: 11px;"
                " padding: 2px 6px;"
                "}"
            )

            ex_id = ex["id"]
            btn.clicked.connect(
                lambda _, eid=ex_id: self.controller.show_exhibition_artworks(eid)
            )

            table.setCellWidget(row, 7, btn)


class ViewExhibitionArtworksWindow(QWidget):
    def __init__(self, controller: AppController):
        super().__init__()
        uic.loadUi("view_exhibition_artwork_visitor.ui", self)
        self.controller = controller

        self.backButton.clicked.connect(
            self.controller.show_artist_view_exhibitions
        )

        self.artworksTable.setEditTriggers(
            QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers
        )

    def load_for_exhibition(self, ex: dict):
        # Update title label maybe with exhibition name
        self.subtitleLabel.setText(f"ARTWORKS IN: {ex['name']}")

        art_ids = ex.get("artworks", [])
        arts = [
            a for a in self.controller.artworks
            if a["id"] in art_ids
        ]

        table = self.artworksTable
        table.setRowCount(len(arts))

        for row, art in enumerate(arts):
            values = [
                str(art["id"]),
                art["title"],
                art["category"],
                art["description"],
                art["date_creation"],
                art["status"],
                art["price"],
            ]
            for col, val in enumerate(values):
                table.setItem(row, col, QTableWidgetItem(val))


# ------------------------- main ------------------------- #

def main():
    app = QApplication(sys.argv)
    controller = AppController()
    controller.show_login()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
