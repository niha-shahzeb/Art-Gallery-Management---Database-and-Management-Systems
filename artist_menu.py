from PyQt5 import uic
from PyQt5.QtWidgets import QWidget

class ArtistMenuWindow(QWidget):
    def __init__(self, controller):
        super().__init__()
        uic.loadUi("ui/artist_menu.ui", self)

        self.controller = controller

        self.uploadButton.clicked.connect(self.controller.open_upload_artwork)
        self.viewArtworkButton.clicked.connect(self.controller.open_view_artworks)
        self.viewExhibitionButton.clicked.connect(self.controller.open_view_exhibitions)
