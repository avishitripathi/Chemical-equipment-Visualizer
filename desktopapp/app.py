import sys
import pandas as pd
from PyQt5.QtWidgets import QApplication, QFileDialog, QTableWidgetItem
from ui_main import MainUI
from api_client import upload_csv, get_summary
import matplotlib.pyplot as plt

class App(MainUI):
    def __init__(self):
        super().__init__()
        self.upload_btn.clicked.connect(self.handle_upload)

    def handle_upload(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        # Upload to backend
        upload_csv(file_path)

        # Load locally for table
        df = pd.read_csv(file_path)
        self.populate_table(df)

        # Fetch summary
        
        summary_list = get_summary()
        print("DEBUG: summary_list =", summary_list)
        

# safe handling for JSON
        if isinstance(summary_list, list) and len(summary_list) > 0:
            summary_data = summary_list[0]['summary']
        elif isinstance(summary_list, dict) and 'summary' in summary_list:
            summary_data = summary_list['summary']
        else:
    # fallback
            self.summary_label.setText("No summary available")
            return

        self.show_summary(summary_data)
        self.plot_chart(summary_data)

    def populate_table(self, df):
        self.table.setRowCount(len(df))
        self.table.setColumnCount(len(df.columns))
        self.table.setHorizontalHeaderLabels(df.columns)

        for row in range(len(df)):
            for col in range(len(df.columns)):
                self.table.setItem(
                    row, col, QTableWidgetItem(str(df.iloc[row, col]))
                )

    def show_summary(self, summary):
        text = (
            f"Total Equipment: {summary['total_count']}\n"
            f"Average Flowrate: {summary['average_flowrate']}\n"
            f"Average Pressure: {summary['average_pressure']}\n"
            f"Average Temperature: {summary['average_temperature']}"
        )
        self.summary_label.setText(text)

    def plot_chart(self, summary):
        types = list(summary["type_distribution"].keys())
        counts = list(summary["type_distribution"].values())

        plt.figure(figsize=(6,4))
        plt.bar(types, counts)
        plt.title("Equipment Type Distribution")
        plt.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec_())