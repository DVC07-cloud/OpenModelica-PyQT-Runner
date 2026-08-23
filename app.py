import sys
import os
import subprocess
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)

class ModelicaRunnerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('OpenModelica GUI Runner')
        self.setGeometry(300, 300, 500, 400)

        layout = QVBoxLayout()

        # Input fields
        start_layout = QHBoxLayout()
        start_layout.addWidget(QLabel("Start Time (s):"))
        self.start_input = QLineEdit("0")
        start_layout.addWidget(self.start_input)

        stop_layout = QHBoxLayout()
        stop_layout.addWidget(QLabel("Stop Time (s):"))
        self.stop_input = QLineEdit("1")
        stop_layout.addWidget(self.stop_input)

        layout.addLayout(start_layout)
        layout.addLayout(stop_layout)

        # Run Button
        self.run_btn = QPushButton("Run Simulation")
        self.run_btn.clicked.connect(self.run_simulation)
        layout.addWidget(self.run_btn)

        # Output Log Box
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        layout.addWidget(self.log_box)

        self.setLayout(layout)

    def run_simulation(self):
        start_time = self.start_input.text().strip()
        stop_time = self.stop_input.text().strip()

        # 1. Validation rule: 0 <= start < stop < 5
        try:
            st = float(start_time)
            sp = float(stop_time)
            if not (0 <= st < sp < 5):
                QMessageBox.warning(self, "Invalid Input", "Time range must satisfy: 0 <= Start Time < Stop Time < 5")
                return
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter valid numeric values for time.")
            return

        # 2. Path to executable
        exe_path = os.path.join(os.getcwd(), "bin", "TwoConnectedTanks.exe")
        
        if not os.path.exists(exe_path):
            QMessageBox.critical(self, "Error", f"Executable not found at:\n{exe_path}")
            return

        # 3. Construct command with override flags
        cmd = [
            exe_path,
            f"-override=startTime={st},stopTime={sp}"
        ]

        self.log_box.append(f"Running command: {' '.join(cmd)}\n")

        # 4. Execute subprocess
        try:
            result = subprocess.run(
                cmd, 
                cwd=os.path.join(os.getcwd(), "bin"),  # Run inside bin folder so init.xml is found
                capture_output=True, 
                text=True, 
                check=False
            )
            
            self.log_box.append("--- OUTPUT ---")
            self.log_box.append(result.stdout)
            if result.stderr:
                self.log_box.append("--- ERRORS / WARNINGS ---")
                self.log_box.append(result.stderr)
                
            self.log_box.append("\nExecution Finished!")

        except Exception as e:
            QMessageBox.critical(self, "Execution Failed", str(e))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = ModelicaRunnerApp()
    ex.show()
    sys.exit(app.exec_())