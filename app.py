import sys
import requests

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon


from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDial,
    QDoubleSpinBox,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QSlider,
    QSpinBox,
    QVBoxLayout,
    QPushButton,
    QWidget,

    
# This program demonstrates how to correctly use QMainWindow and QWidget together.
# QMainWindow manages the main application window (menus, toolbars, status bar, etc.),
# but cannot have a layout directly. Instead, we create a separate QWidget (Widget class)
# that holds our main page layout and widgets, then set it as the central widget
# of the QMainWindow using setCentralWidget(). This is the standard PyQt structure
# for building scalable GUI applications.
  
    
)

class ISSAPI():
    def get_iss_data():
        url = "https://api.wheretheiss.at/v1/satellites/25544"
        response = requests.get(url)
        
        # error handling
        if response.status_code == 200:
            print("Successfully connected to API")
            data = response.json()
            return data
        else:
            print(f"Error: {response.status_code}")
    
    
class Widget(QWidget):
    def __init__(self):
        super().__init__()
        
        page_layout = QVBoxLayout()
        
        name_label = QLabel("ISS Position")
        longitude_label = QLabel("Longitude:")
        latitude_label = QLabel("Latitude:")
        get_data_btn = QPushButton("Get Location")
        
        def update_label():
            get_data = ISSAPI.get_iss_data()
            longitude_label.setText(f"Longitude: {get_data['longitude']}")
            latitude_label.setText(f"Latitude: {get_data['latitude']}")
        
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            

        get_data_btn.clicked.connect(update_label)
       
        page_layout.addWidget(name_label)
        page_layout.addWidget(longitude_label)
        page_layout.addWidget(latitude_label)
        page_layout.addWidget(get_data_btn)
        
        # Set layout
        self.setLayout(page_layout)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("ISS Tracker")
        self.setMinimumSize(400,200)
        # layout - Qmainwindow handles toolbars but QWidget handles the main body layouts etc
        self.setCentralWidget(Widget())
        self.imageLogo = QPixmap("images/satellite.png")
        self.setWindowIcon(QIcon(self.imageLogo))
        
             
 
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
