import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFileDialog, QMessageBox
)
from PyQt5.QtGui import QPixmap, QFont, QColor, QPalette
from PyQt5.QtCore import Qt
import cv2

# ---- IMPORT YOUR PROCESSING FUNCTIONS ----
from image_processing import make_pencil_sketch, cartoonify_image


class ArtifyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Artify - Pencil Sketch & Cartoonify")
        self.setGeometry(100, 100, 1100, 680)

        self.image_path = None
        self.result_path = None

        # --------------------- PURPLE BACKGROUND ---------------------
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor("#b388eb"))
        self.setPalette(palette)

        # --------------------- HEADER TITLE ---------------------
        title = QLabel("ARTIFY")
        title.setFont(QFont("Arial", 48, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: white; letter-spacing: 5px;")

        subtitle = QLabel("Some people are Artists, and some themselves are Art! \n\n Art is a therapy, not everyone get to experience it. \n Start with a photo, end with art.🩷")
        subtitle.setFont(QFont("Arial", 16))
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #f0e6ff; margin-bottom: 20px;")

        # --------------------- BUTTONS ---------------------
        self.open_btn = QPushButton("Upload Image")
        self.sketch_btn = QPushButton("Sketchify")
        self.cartoon_btn = QPushButton("Cartoonify")
        self.save_btn = QPushButton("Save your Art")

        for button in [self.open_btn, self.sketch_btn, self.cartoon_btn, self.save_btn]:
            button.setStyleSheet("""
                QPushButton {
                    background-color: #7e57c2;
                    color: white;
                    padding: 12px;
                    border-radius: 12px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #9575cd;
                }
            """)

        self.open_btn.clicked.connect(self.open_image)
        self.sketch_btn.clicked.connect(self.create_sketch)
        self.cartoon_btn.clicked.connect(self.cartoonify)
        self.save_btn.clicked.connect(self.save_art)

        # --------------------- IMAGE DISPLAY AREAS ---------------------
        self.original_label = QLabel("Original Image")
        self.original_label.setAlignment(Qt.AlignCenter)
        self.original_label.setStyleSheet("""
            background: white;
            border-radius: 15px;
            font-size: 14px;
            color: gray;
            padding: 10px;
        """)

        self.result_label = QLabel("Your Art")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setStyleSheet("""
            background: white;
            border-radius: 15px;
            font-size: 14px;
            color: gray;
            padding: 10px;
        """)

        # --------------------- LAYOUT ---------------------
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.open_btn)
        btn_layout.addWidget(self.sketch_btn)
        btn_layout.addWidget(self.cartoon_btn)
        btn_layout.addWidget(self.save_btn)

        image_layout = QHBoxLayout()
        image_layout.addWidget(self.original_label, 50)
        image_layout.addWidget(self.result_label, 50)

        main_layout = QVBoxLayout()
        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)
        main_layout.addLayout(btn_layout)
        main_layout.addLayout(image_layout)

        self.setLayout(main_layout)

        # Random quotes
        self.quotes = [
            "Your art is ready! 🎨",
            "Here comes your masterpiece! ✨",
            "Artify has crafted your creation!🎀",
            "Your creativity shines here! 💜",
            "Your new artwork is born! 🌟"
        ]

    # ---------------------------- FUNCTIONS ----------------------------

    def open_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select Image", "", "Images (*.jpg *.png)")
        if path:
            self.image_path = path
            pixmap = QPixmap(path).scaled(400, 400, Qt.KeepAspectRatio)
            self.original_label.setPixmap(pixmap)

    def create_sketch(self):
        if not self.image_path:
            QMessageBox.warning(self, "Error", "Please upload an image first.")
            return

        output_path = make_pencil_sketch(self.image_path)
        if output_path is None:
            QMessageBox.warning(self, "Error", "Unable to process image.")
            return

        self.result_path = output_path
        self.show_result(output_path)

    def cartoonify(self):
        if not self.image_path:
            QMessageBox.warning(self, "Error", "Please upload an image first.")
            return

        output_path = cartoonify_image(self.image_path)
        if output_path is None:
            QMessageBox.warning(self, "Error", "Unable to process image.")
            return

        self.result_path = output_path
        self.show_result(output_path)

    def show_result(self, path):
        pixmap = QPixmap(path).scaled(400, 400, Qt.KeepAspectRatio)
        self.result_label.setPixmap(pixmap)

        QMessageBox.information(self, "Artify", random.choice(self.quotes))

    def save_art(self):
        if not self.result_path:
            QMessageBox.warning(self, "Error", "No artwork to save.")
            return

        save_path, _ = QFileDialog.getSaveFileName(self, "Save Image", "", "Images (*.jpg *.png)")
        if save_path:
            img = cv2.imread(self.result_path)
            cv2.imwrite(save_path, img)
            QMessageBox.information(self, "Saved", "Your artwork has been saved!")


# ---------------------------- RUN APP ----------------------------
app = QApplication(sys.argv)
window = ArtifyApp()
window.show()
sys.exit(app.exec_())
