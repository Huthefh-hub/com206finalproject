import sys
from datetime import datetime
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QFrame
from PySide6.QtCore import Qt

class Ui_AgeCalculator(object):
    def setupUi(self, AgeForm):
        AgeForm.setObjectName("AgeForm")
        AgeForm.resize(450, 520)
        AgeForm.setStyleSheet("background-color: #f5f6fa;")
        
        self.mainLayout = QVBoxLayout(AgeForm)
        self.mainLayout.setContentsMargins(40, 50, 40, 50)
        self.mainLayout.setSpacing(20)
        
        self.titleLabel = QLabel("Age Calculator")
        self.titleLabel.setStyleSheet("font-size: 28px; font-weight: bold; color: #2f3640;")
        self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.mainLayout.addWidget(self.titleLabel)
        
        self.frame = QFrame(AgeForm)
        self.frameLayout = QVBoxLayout(self.frame)
        self.frameLayout.setSpacing(15)
        
        self.nameInput = QLineEdit()
        self.nameInput.setPlaceholderText("Enter your name")
        self.nameInput.setStyleSheet("padding: 12px; font-size: 15px; border-radius: 4px; border: 1px solid #dcdde1; background-color: #ffffff;")
        self.frameLayout.addWidget(self.nameInput)
        
        self.yearInput = QLineEdit()
        self.yearInput.setPlaceholderText("Enter your birth year")
        self.yearInput.setStyleSheet("padding: 12px; font-size: 15px; border-radius: 4px; border: 1px solid #dcdde1; background-color: #ffffff;")
        self.frameLayout.addWidget(self.yearInput)
        
        self.mainLayout.addWidget(self.frame)
        
        self.btnCalculate = QPushButton("Calculate Age")
        self.btnCalculate.setStyleSheet("background-color: #00a8ff; color: white; padding: 14px; font-size: 16px; font-weight: bold; border-radius: 4px;")
        self.mainLayout.addWidget(self.btnCalculate)
        
        self.resultBox = QLabel("")
        self.resultBox.setStyleSheet("font-size: 16px; padding: 15px; border-radius: 4px;")
        self.resultBox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resultBox.setWordWrap(True)
        self.resultBox.hide()
        self.mainLayout.addWidget(self.resultBox)

class AgeApp(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AgeCalculator()
        self.ui.setupUi(self)
        
        self.ui.btnCalculate.clicked.connect(self.run_logic)

    def run_logic(self):
        name = self.ui.nameInput.text().strip()
        year = self.ui.yearInput.text().strip()
        
        if not name or not year:
            self.show_error("Please fill all fields!")
            return
            
        try:
            age = datetime.now().year - int(year)
            if int(year) > datetime.now().year or int(year) < 1900:
                self.show_error("Invalid birth year!")
            else:
                self.show_success(f"Hello {name}!\nYour current age is {age} years old.")
        except ValueError:
            self.show_error("Year must be numbers!")

    def show_error(self, message):
        self.ui.resultBox.setStyleSheet("background-color: #fdadb2; color: #c0392b; padding: 12px; border-radius: 4px;")
        self.ui.resultBox.setText(message)
        self.ui.resultBox.show()

    def show_success(self, message):
        self.ui.resultBox.setStyleSheet("background-color: #d4edda; color: #155724; padding: 12px; border-radius: 4px; border: 1px solid #c3e6cb;")
        self.ui.resultBox.setText(message)
        self.ui.resultBox.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AgeApp()
    window.show()
    sys.exit(app.exec())