#!/usr/bin/env python3
"""
Neptune RAT V2 - Client Builder GUI
"""

import sys
import os
import json
import base64
import tempfile
import traceback
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import qdarkstyle
from PIL import Image
import io

class ClientBuilder(QMainWindow):
    def __init__(self):
        super().__init__()
        self.config = {
            'host': '127.0.0.1',
            'port': 4782,
            'options': {},
            'output': 'client.exe',
            'icon': '',
            'compile_method': 'PyInstaller'
        }
        self.init_ui()
        
    def init_ui(self):
        """Inicializa a interface"""
        self.setWindowTitle("Neptune RAT V2 - Client Builder")
        self.setGeometry(100, 100, 800, 600)
        
        # Tenta carregar ícone
        try:
            icon_path = os.path.join("..", "Data", "icons", "builder.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except:
            pass
        
        # Aplicar tema escuro
        self.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
        
        # Layout principal
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Título
        title = QLabel("🛠️ yashi RAT V2 - Client Builder")
        title.setStyleSheet("font-size: 16pt; font-weight: bold; padding: 10px;")
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Abas
        self.tab_widget = QTabWidget()
        
        # Aba: Connection
        connection_tab = self.create_connection_tab()
        self.tab_widget.addTab(connection_tab, "🔌 Connection")
        
        # Aba: Build Options
        options_tab = self.create_options_tab()
        self.tab_widget.addTab(options_tab, "⚙️ Build Options")
        
        # Aba: Persistence
        persistence_tab = self.create_persistence_tab()
        self.tab_widget.addTab(persistence_tab, "📌 Persistence")
        
        # Aba: Advanced
        advanced_tab = self.create_advanced_tab()
        self.tab_widget.addTab(advanced_tab, "🚀 Advanced")
        
        main_layout.addWidget(self.tab_widget)
        
        # Barra de status
        self.status_bar = self.statusBar()
        self.status_label = QLabel("Ready to build")
        self.status_bar.addPermanentWidget(self.status_label)
        
        # Botões de ação
        button_layout = QHBoxLayout()
        
        save_btn = QPushButton("💾 Save Configuration")
        save_btn.clicked.connect(self.save_config)
        
        load_btn = QPushButton("📂 Load Configuration")
        load_btn.clicked.connect(self.load_config)
        
        build_btn = QPushButton("🚀 Build Client")
        build_btn.clicked.connect(self.build_client)
        build_btn.setStyleSheet("background-color: #2a82da; color: white; font-weight: bold;")
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(load_btn)
        button_layout.addWidget(build_btn)
        button_layout.addStretch()
        
        main_layout.addLayout(button_layout)
        
    def create_connection_tab(self):
        """Cria aba de conexão"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Grupo de conexão
        group = QGroupBox("Connection Settings")
        group_layout = QVBoxLayout(group)
        
        # Host
        host_layout = QHBoxLayout()
        host_layout.addWidget(QLabel("Server Host:"))
        
        self.host_input = QLineEdit()
        self.host_input.setText(self.config['host'])
        self.host_input.textChanged.connect(lambda: self.update_config('host', self.host_input.text()))
        host_layout.addWidget(self.host_input)
        
        group_layout.addLayout(host_layout)
        
        # Port
        port_layout = QHBoxLayout()
        port_layout.addWidget(QLabel("Server Port:"))
        
        self.port_input = QSpinBox()
        self.port_input.setRange(1, 65535)
        self.port_input.setValue(self.config['port'])
        self.port_input.valueChanged.connect(lambda: self.update_config('port', self.port_input.value()))
        port_layout.addWidget(self.port_input)
        
        group_layout.addLayout(port_layout)
        
        # Teste de conexão
        test_btn = QPushButton("🔍 Test Connection")
        test_btn.clicked.connect(self.test_connection)
        group_layout.addWidget(test_btn)
        
        layout.addWidget(group)
        layout.addStretch()
        
        return tab
        
    def create_options_tab(self):
        """Cria aba de opções de build"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Opções principais
        main_group = QGroupBox("Build Options")
        main_layout = QVBoxLayout(main_group)
        
        # Rootkit
        self.rootkit_cb = QCheckBox("Rootkit (Hide Process)")
        self.rootkit_cb.stateChanged.connect(lambda: self.update_option('rootkit', self.rootkit_cb.isChecked()))
        main_layout.addWidget(self.rootkit_cb)
        
        # Startup
        self.startup_cb = QCheckBox("Startup Persistence")
        self.startup_cb.stateChanged.connect(lambda: self.update_option('startup', self.startup_cb.isChecked()))
        main_layout.addWidget(self.startup_cb)
        
        # Anti-VM
        self.antivm_cb = QCheckBox("Anti-VM Detection")
        self.antivm_cb.stateChanged.connect(lambda: self.update_option('antivm', self.antivm_cb.isChecked()))
        main_layout.addWidget(self.antivm_cb)
        
        # Anti-Debug
        self.antidebug_cb = QCheckBox("Anti-Debug")
        self.antidebug_cb.stateChanged.connect(lambda: self.update_option('antidebug', self.antidebug_cb.isChecked()))
        main_layout.addWidget(self.antidebug_cb)
        
        layout.addWidget(main_group)
        
        return tab
        
    def create_persistence_tab(self):
        """Cria aba de persistência"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        group = QGroupBox("Persistence Methods")
        group_layout = QVBoxLayout(group)
        
        # Métodos de persistência
        self.registry_cb = QCheckBox("Registry Run Key")
        self.registry_cb.stateChanged.connect(lambda: self.update_option('registry_persistence', self.registry_cb.isChecked()))
        group_layout.addWidget(self.registry_cb)
        
        self.scheduled_cb = QCheckBox("Scheduled Task")
        self.scheduled_cb.stateChanged.connect(lambda: self.update_option('scheduled_task', self.scheduled_cb.isChecked()))
        group_layout.addWidget(self.scheduled_cb)
        
        self.startup_folder_cb = QCheckBox("Startup Folder")
        self.startup_folder_cb.stateChanged.connect(lambda: self.update_option('startup_folder', self.startup_folder_cb.isChecked()))
        group_layout.addWidget(self.startup_folder_cb)
        
        layout.addWidget(group)
        layout.addStretch()
        
        return tab
        
    def create_advanced_tab(self):
        """Cria aba avançada"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Configurações de output
        output_group = QGroupBox("Output Settings")
        output_layout = QVBoxLayout(output_group)
        
        # Nome do arquivo
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Output Filename:"))
        
        self.output_input = QLineEdit()
        self.output_input.setText(self.config['output'])
        self.output_input.textChanged.connect(lambda: self.update_config('output', self.output_input.text()))
        name_layout.addWidget(self.output_input)
        
        browse_btn = QPushButton("📁 Browse...")
        browse_btn.clicked.connect(self.browse_output)
        name_layout.addWidget(browse_btn)
        
        output_layout.addLayout(name_layout)
        
        # Ícone
        icon_layout = QHBoxLayout()
        icon_layout.addWidget(QLabel("Icon:"))
        
        self.icon_input = QLineEdit()
        self.icon_input.setPlaceholderText("Select icon file (.ico)")
        icon_layout.addWidget(self.icon_input)
        
        icon_btn = QPushButton("🎨 Select Icon...")
        icon_btn.clicked.connect(self.select_icon)
        icon_layout.addWidget(icon_btn)
        
        output_layout.addLayout(icon_layout)
        
        layout.addWidget(output_group)
        
        # Opções de ofuscação
        obfuscation_group = QGroupBox("Obfuscation")
        obfuscation_layout = QVBoxLayout(obfuscation_group)
        
        self.obfuscate_cb = QCheckBox("Enable Code Obfuscation")
        self.obfuscate_cb.stateChanged.connect(lambda: self.update_option('obfuscation', self.obfuscate_cb.isChecked()))
        obfuscation_layout.addWidget(self.obfuscate_cb)
        
        self.encrypt_cb = QCheckBox("Encrypt Strings")
        self.encrypt_cb.stateChanged.connect(lambda: self.update_option('encrypt_strings', self.encrypt_cb.isChecked()))
        obfuscation_layout.addWidget(self.encrypt_cb)
        
        layout.addWidget(obfuscation_group)
        layout.addStretch()
        
        return tab
        
    def update_config(self, key, value):
        """Atualiza configuração"""
        self.config[key] = value
        
    def update_option(self, option, enabled):
        """Atualiza opção"""
        if enabled:
            self.config['options'][option] = True
        elif option in self.config['options']:
            del self.config['options'][option]
            
    def test_connection(self):
        """Testa conexão com servidor"""
        host = self.host_input.text()
        port = self.port_input.value()
        
        try:
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((host, port))
            sock.close()
            
            if result == 0:
                QMessageBox.information(self, "Success", f"✅ Connection to {host}:{port} successful!")
            else:
                QMessageBox.warning(self, "Failed", f"❌ Cannot connect to {host}:{port}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"⚠️ Connection error: {str(e)}")
            
    def save_config(self):
        """Salva configuração"""
        try:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Save Configuration", "", "JSON Files (*.json)"
            )
            
            if file_path:
                with open(file_path, 'w') as f:
                    json.dump(self.config, f, indent=4)
                    
                self.status_label.setText(f"Configuration saved to {file_path}")
                QMessageBox.information(self, "Success", "✅ Configuration saved successfully!")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"❌ Error saving configuration: {str(e)}")
                
    def load_config(self):
        """Carrega configuração"""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Load Configuration", "", "JSON Files (*.json)"
            )
            
            if file_path:
                with open(file_path, 'r') as f:
                    self.config = json.load(f)
                    
                # Atualiza UI
                self.host_input.setText(self.config.get('host', ''))
                self.port_input.setValue(self.config.get('port', 4782))
                self.output_input.setText(self.config.get('output', 'client.exe'))
                
                # Atualiza checkboxes
                options = self.config.get('options', {})
                self.rootkit_cb.setChecked(options.get('rootkit', False))
                self.startup_cb.setChecked(options.get('startup', False))
                self.antivm_cb.setChecked(options.get('antivm', False))
                self.antidebug_cb.setChecked(options.get('antidebug', False))
                self.registry_cb.setChecked(options.get('registry_persistence', False))
                self.scheduled_cb.setChecked(options.get('scheduled_task', False))
                self.startup_folder_cb.setChecked(options.get('startup_folder', False))
                self.obfuscate_cb.setChecked(options.get('obfuscation', False))
                self.encrypt_cb.setChecked(options.get('encrypt_strings', False))
                
                self.status_label.setText(f"Configuration loaded from {file_path}")
                QMessageBox.information(self, "Success", "✅ Configuration loaded successfully!")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"❌ Error loading configuration: {str(e)}")
                
    def browse_output(self):
        """Seleciona local de output"""
        try:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Select Output File", "", "Executable Files (*.exe)"
            )
            
            if file_path:
                self.output_input.setText(file_path)
                self.update_config('output', file_path)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"❌ Error selecting output: {str(e)}")
            
    def select_icon(self):
        """Seleciona ícone"""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select Icon", "", "Icon Files (*.ico)"
            )
            
            if file_path:
                self.icon_input.setText(file_path)
                self.update_config('icon', file_path)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"❌ Error selecting icon: {str(e)}")
            
    def build_client(self):
        """Constrói o cliente"""
        # Verifica se PyInstaller está instalado
        try:
            import PyInstaller
        except ImportError:
            reply = QMessageBox.question(
                self, "PyInstaller Required",
                "PyInstaller is required to build the client.\nDo you want to install it now?",
                QMessageBox.Yes | QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                import subprocess
                import sys
                
                try:
                    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
                    QMessageBox.information(self, "Success", "✅ PyInstaller installed successfully!")
                except:
                    QMessageBox.critical(self, "Error", "❌ Failed to install PyInstaller")
                    return
            else:
                return
                
        # Cria cliente com configurações
        output_path = self.output_input.text()
        if not output_path:
            QMessageBox.warning(self, "Warning", "⚠️ Please specify output filename")
            return
            
        # Mostra diálogo de progresso
        progress_dialog = QProgressDialog("Building client...", "Cancel", 0, 0, self)
        progress_dialog.setWindowTitle("Building")
        progress_dialog.setWindowModality(Qt.WindowModal)
        progress_dialog.show()
        
        try:
            # Cria diretório temporário
            temp_dir = tempfile.mkdtemp()
            
            # Cria arquivo de configuração
            config_file = os.path.join(temp_dir, 'config.json')
            with open(config_file, 'w') as f:
                json.dump(self.config, f)
            
            # Gera script do cliente
            client_script = self.generate_client_script()
            script_path = os.path.join(temp_dir, 'client.py')
            
            with open(script_path, 'w', encoding='utf-8') as f:
                f.write(client_script)
            
            # Prepara comando PyInstaller
            cmd = [
                'pyinstaller',
                '--onefile',
                '--noconsole',
                '--clean'
            ]
            
            # Adiciona ícone se especificado
            icon_path = self.icon_input.text()
            if icon_path and os.path.exists(icon_path):
                cmd.extend(['--icon', icon_path])
            
            # Adiciona nome
            output_name = os.path.splitext(os.path.basename(output_path))[0]
            cmd.extend(['--name', output_name])
            
            # Arquivo principal
            cmd.append(script_path)
            
            # Diretórios
            cmd.extend(['--workpath', os.path.join(temp_dir, 'build')])
            cmd.extend(['--distpath', os.path.dirname(output_path) or '.'])
            cmd.extend(['--specpath', temp_dir])
            
            # Executa
            import subprocess
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            progress_dialog.close()
            
            if result.returncode == 0:
                self.status_label.setText(f"✅ Client built successfully: {output_path}")
                QMessageBox.information(
                    self, "Success",
                    f"✅ Client built successfully!\n\n"
                    f"📁 Output: {output_path}\n"
                    f"📏 Size: {os.path.getsize(output_path) if os.path.exists(output_path) else 0} bytes"
                )
            else:
                QMessageBox.critical(
                    self, "Build Failed",
                    f"❌ Build failed with error:\n\n{result.stderr[:500]}..."
                )
                
        except Exception as e:
            progress_dialog.close()
            QMessageBox.critical(self, "Error", f"❌ Build error: {str(e)}")
            
        finally:
            # Limpa arquivos temporários
            try:
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            except:
                pass
                
    def generate_client_script(self):
        """Gera script do cliente com configurações embutidas"""
        # Lê o stub do cliente
        stub_path = os.path.join("client", "stub.py")
        
        if os.path.exists(stub_path):
            with open(stub_path, 'r', encoding='utf-8') as f:
                stub_content = f.read()
        else:
            # Cria stub básico se não existir
            stub_content = """
#!/usr/bin/env python3
# yashi RAT V2 - Client Stub
import sys
import os

SERVER_HOST = "{host}"
SERVER_PORT = {port}
BUILD_OPTIONS = {options}

def main():
    print(f"yashi RAT")
    print(f"Server: {SERVER_HOST}:{SERVER_PORT}")
    print(f"Options: {BUILD_OPTIONS}")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
"""
        
        # Substitui variáveis
        host = self.config['host']
        port = self.config['port']
        options = json.dumps(self.config['options'])
        
        client_script = stub_content.replace("{host}", host)
        client_script = client_script.replace("{port}", str(port))
        client_script = client_script.replace("{options}", options)
        
        return client_script

def main():
    try:
        app = QApplication(sys.argv)
        app.setStyle('Fusion')
        
        # Aplica tema escuro
        app.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())
        
        window = ClientBuilder()
        window.show()
        
        sys.exit(app.exec_())
        
    except Exception as e:
        print(f"FATAL ERROR: {e}")
        traceback.print_exc()
        if sys.platform == 'win32':
            input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()