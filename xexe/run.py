#!/usr/bin/env python3
"""
yashi RAT V2 - Main Launcher
"""

import sys
import os
import subprocess
from PyQt5.QtWidgets import QApplication, QMessageBox, QPushButton, QVBoxLayout, QWidget, QLabel
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt
import qdarkstyle

class Launcher(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("yashi RAT V2 - Launcher")
        self.setGeometry(300, 300, 400, 300)
        
        # Tenta carregar o ícone
        try:
            icon_path = os.path.join("Data", "icons", "neptune.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except:
            pass
        
        # Aplica tema escuro
        self.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        # Título
        title = QLabel("🌊 yashi RAT V2")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: #2a82da; padding: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Subtítulo
        subtitle = QLabel("Remote Administration Tool")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: #888; padding-bottom: 30px;")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)
        
        # Botão do servidor
        server_btn = QPushButton("🚀 Start Server")
        server_btn.setMinimumHeight(50)
        server_btn.setStyleSheet("""
            QPushButton {
                background-color: #2a82da;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14pt;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #1a6dba;
            }
        """)
        server_btn.clicked.connect(self.start_server)
        layout.addWidget(server_btn)
        
        # Botão do builder
        builder_btn = QPushButton("🛠️ Client Builder")
        builder_btn.setMinimumHeight(50)
        builder_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 14pt;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        builder_btn.clicked.connect(self.start_builder)
        layout.addWidget(builder_btn)
        
        # Botão de saída
        exit_btn = QPushButton("❌ Exit")
        exit_btn.setMinimumHeight(40)
        exit_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 12pt;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        exit_btn.clicked.connect(self.close)
        layout.addWidget(exit_btn)
        
        # Nota
        note = QLabel("⚠️ For educational purposes only")
        note.setStyleSheet("color: #ffc107; padding-top: 20px; font-size: 10pt;")
        note.setAlignment(Qt.AlignCenter)
        layout.addWidget(note)
        
        self.setLayout(layout)
    
    def start_server(self):
        """Inicia o servidor em um processo separado"""
        server_path = os.path.join("SERVER", "server_main.py")
        
        if not os.path.exists(server_path):
            QMessageBox.critical(self, "Error", 
                               f"Server not found at: {server_path}")
            return
        
        try:
            # Fecha o launcher
            self.close()
            
            # Inicia o servidor
            current_dir = os.getcwd()
            python_exe = sys.executable
            
            if sys.platform == 'win32':
                # Windows - cria novo console
                cmd = f'cd /d "{current_dir}" && "{python_exe}" "{server_path}"'
                subprocess.Popen(f'start cmd /k "{cmd}"', shell=True)
            else:
                # Linux/Mac
                subprocess.Popen([python_exe, server_path])
                
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Cannot start server: {e}")
    
    def start_builder(self):
        """Inicia o builder em um processo separado"""
        builder_path = os.path.join("builder", "builder_gui.py")
        
        if not os.path.exists(builder_path):
            QMessageBox.critical(self, "Error", 
                               f"Builder not found at: {builder_path}")
            return
        
        try:
            # Fecha o launcher
            self.close()
            
            # Inicia o builder
            current_dir = os.getcwd()
            python_exe = sys.executable
            
            if sys.platform == 'win32':
                cmd = f'cd /d "{current_dir}" && "{python_exe}" "{builder_path}"'
                subprocess.Popen(f'start cmd /k "{cmd}"', shell=True)
            else:
                subprocess.Popen([python_exe, builder_path])
                
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Cannot start builder: {e}")

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Aplica tema escuro
    app.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
    
    window = Launcher()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()