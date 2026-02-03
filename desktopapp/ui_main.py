from PyQt5.QtWidgets import (
    QWidget, QPushButton, QVBoxLayout, QLabel,
    QFileDialog, QTableWidget, QTableWidgetItem
)

class MainUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Visualizer")
        self.setGeometry(100, 100, 900, 600)

        self.layout = QVBoxLayout()

        self.upload_btn = QPushButton("Upload CSV")
        self.summary_label = QLabel("Summary will appear here")

        self.table = QTableWidget()

        self.layout.addWidget(self.upload_btn)
        self.layout.addWidget(self.summary_label)
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)