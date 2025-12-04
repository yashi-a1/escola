"""
Neptune RAT V2 - Client Database
"""

import sqlite3
import json
import os
from datetime import datetime
from PyQt5.QtCore import QObject, pyqtSignal

class ClientDatabase(QObject):
    """Gerencia o banco de dados de clientes conectados"""
    
    # Sinais para atualização da UI
    client_added = pyqtSignal(dict)
    client_updated = pyqtSignal(dict)
    client_removed = pyqtSignal(str)
    
    def __init__(self, db_path=None):
        super().__init__()
        if db_path is None:
            db_path = os.path.join("Data", "clients.db")
        
        # Garante que o diretório existe
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.db_path = db_path
        self.init_database()
        
    def init_database(self):
        """Inicializa o banco de dados"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Tabela de clientes
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clients (
                    client_id TEXT PRIMARY KEY,
                    hostname TEXT,
                    ip TEXT,
                    os TEXT,
                    username TEXT,
                    cpu TEXT,
                    ram TEXT,
                    country TEXT,
                    antivirus TEXT,
                    privilege TEXT,
                    first_seen TEXT,
                    last_seen TEXT,
                    status TEXT,
                    version TEXT
                )
            ''')
            
            # Tabela de comandos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS commands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id TEXT,
                    command TEXT,
                    timestamp TEXT,
                    result TEXT,
                    success INTEGER
                )
            ''')
            
            # Tabela de arquivos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS files (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id TEXT,
                    filename TEXT,
                    path TEXT,
                    size INTEGER,
                    action TEXT,
                    timestamp TEXT,
                    completed INTEGER
                )
            ''')
            
            # Tabela de logs
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id TEXT,
                    log_type TEXT,
                    message TEXT,
                    timestamp TEXT
                )
            ''')
            
            conn.commit()
            conn.close()
            print(f"Database initialized at: {self.db_path}")
            
        except Exception as e:
            print(f"Error initializing database: {e}")
            raise
        
    def add_client(self, client_id, client_info):
        """Adiciona um novo cliente ao banco de dados"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                INSERT OR REPLACE INTO clients 
                (client_id, hostname, ip, os, username, cpu, ram, country, 
                 antivirus, privilege, first_seen, last_seen, status, version)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                client_id,
                client_info.get('hostname', 'Unknown'),
                client_info.get('ip', 'Unknown'),
                client_info.get('os', 'Unknown'),
                client_info.get('username', 'Unknown'),
                client_info.get('cpu', 'Unknown'),
                client_info.get('ram', 'Unknown'),
                client_info.get('country', 'Unknown'),
                client_info.get('antivirus', 'Unknown'),
                client_info.get('privilege', 'Unknown'),
                timestamp,
                timestamp,
                'online',
                client_info.get('version', '1.0')
            ))
            
            conn.commit()
            conn.close()
            
            # Emite sinal
            client_info['client_id'] = client_id
            client_info['status'] = 'online'
            self.client_added.emit(client_info)
            
            return True
            
        except Exception as e:
            print(f"Error adding client: {e}")
            return False
        
    def update_client(self, client_id, client_info):
        """Atualiza informações do cliente"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                UPDATE clients 
                SET hostname = ?, ip = ?, os = ?, username = ?, cpu = ?, ram = ?, 
                    country = ?, antivirus = ?, privilege = ?, last_seen = ?, 
                    status = ?, version = ?
                WHERE client_id = ?
            ''', (
                client_info.get('hostname', 'Unknown'),
                client_info.get('ip', 'Unknown'),
                client_info.get('os', 'Unknown'),
                client_info.get('username', 'Unknown'),
                client_info.get('cpu', 'Unknown'),
                client_info.get('ram', 'Unknown'),
                client_info.get('country', 'Unknown'),
                client_info.get('antivirus', 'Unknown'),
                client_info.get('privilege', 'Unknown'),
                timestamp,
                client_info.get('status', 'online'),
                client_info.get('version', '1.0'),
                client_id
            ))
            
            conn.commit()
            conn.close()
            
            # Emite sinal
            client_info['client_id'] = client_id
            self.client_updated.emit(client_info)
            
            return True
            
        except Exception as e:
            print(f"Error updating client: {e}")
            return False
        
    def remove_client(self, client_id):
        """Remove um cliente do banco de dados"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM clients WHERE client_id = ?', (client_id,))
            
            conn.commit()
            conn.close()
            
            # Emite sinal
            self.client_removed.emit(client_id)
            
            return True
            
        except Exception as e:
            print(f"Error removing client: {e}")
            return False
        
    def get_client(self, client_id):
        """Obtém informações de um cliente"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM clients WHERE client_id = ?', (client_id,))
            row = cursor.fetchone()
            
            conn.close()
            
            if row:
                return {
                    'client_id': row[0],
                    'hostname': row[1],
                    'ip': row[2],
                    'os': row[3],
                    'username': row[4],
                    'cpu': row[5],
                    'ram': row[6],
                    'country': row[7],
                    'antivirus': row[8],
                    'privilege': row[9],
                    'first_seen': row[10],
                    'last_seen': row[11],
                    'status': row[12],
                    'version': row[13]
                }
            return None
            
        except Exception as e:
            print(f"Error getting client: {e}")
            return None
        
    def get_all_clients(self):
        """Obtém todos os clientes"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM clients ORDER BY last_seen DESC')
            rows = cursor.fetchall()
            
            clients = []
            for row in rows:
                clients.append({
                    'client_id': row[0],
                    'hostname': row[1],
                    'ip': row[2],
                    'os': row[3],
                    'username': row[4],
                    'cpu': row[5],
                    'ram': row[6],
                    'country': row[7],
                    'antivirus': row[8],
                    'privilege': row[9],
                    'first_seen': row[10],
                    'last_seen': row[11],
                    'status': row[12],
                    'version': row[13]
                })
            
            conn.close()
            return clients
            
        except Exception as e:
            print(f"Error getting all clients: {e}")
            return []
        
    def add_command(self, client_id, command, result="", success=True):
        """Registra um comando executado"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                INSERT INTO commands (client_id, command, timestamp, result, success)
                VALUES (?, ?, ?, ?, ?)
            ''', (client_id, command, timestamp, result, 1 if success else 0))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            print(f"Error adding command: {e}")
            return False
        
    def get_client_commands(self, client_id, limit=50):
        """Obtém comandos executados por um cliente"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM commands 
                WHERE client_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (client_id, limit))
            
            rows = cursor.fetchall()
            commands = []
            for row in rows:
                commands.append({
                    'id': row[0],
                    'client_id': row[1],
                    'command': row[2],
                    'timestamp': row[3],
                    'result': row[4],
                    'success': bool(row[5])
                })
            
            conn.close()
            return commands
            
        except Exception as e:
            print(f"Error getting commands: {e}")
            return []
        
    def add_file_record(self, client_id, filename, path="", size=0, action="upload"):
        """Registra uma operação de arquivo"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                INSERT INTO files (client_id, filename, path, size, action, timestamp, completed)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (client_id, filename, path, size, action, timestamp, 1))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            print(f"Error adding file record: {e}")
            return False
        
    def add_log(self, client_id, log_type, message):
        """Adiciona um log"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                INSERT INTO logs (client_id, log_type, message, timestamp)
                VALUES (?, ?, ?, ?)
            ''', (client_id, log_type, message, timestamp))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            print(f"Error adding log: {e}")
            return False
        
    def get_client_logs(self, client_id, limit=100):
        """Obtém logs de um cliente"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM logs 
                WHERE client_id = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (client_id, limit))
            
            rows = cursor.fetchall()
            logs = []
            for row in rows:
                logs.append({
                    'id': row[0],
                    'client_id': row[1],
                    'log_type': row[2],
                    'message': row[3],
                    'timestamp': row[4]
                })
            
            conn.close()
            return logs
            
        except Exception as e:
            print(f"Error getting logs: {e}")
            return []
        
    def set_client_status(self, client_id, status):
        """Define o status de um cliente (online/offline)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute('''
                UPDATE clients 
                SET status = ?, last_seen = ?
                WHERE client_id = ?
            ''', (status, timestamp, client_id))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            print(f"Error setting client status: {e}")
            return False
        
    def get_statistics(self):
        """Obtém estatísticas"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Total de clientes
            cursor.execute('SELECT COUNT(*) FROM clients')
            total_clients = cursor.fetchone()[0]
            
            # Clientes online
            cursor.execute('SELECT COUNT(*) FROM clients WHERE status = "online"')
            online_clients = cursor.fetchone()[0]
            
            # Total de comandos
            cursor.execute('SELECT COUNT(*) FROM commands')
            total_commands = cursor.fetchone()[0]
            
            # Comandos bem sucedidos
            cursor.execute('SELECT COUNT(*) FROM commands WHERE success = 1')
            successful_commands = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'total_clients': total_clients,
                'online_clients': online_clients,
                'total_commands': total_commands,
                'successful_commands': successful_commands,
                'success_rate': (successful_commands / total_commands * 100) if total_commands > 0 else 0
            }
            
        except Exception as e:
            print(f"Error getting statistics: {e}")
            return {}
        
    def close(self):
        """Fecha a conexão com o banco de dados"""
        pass  # SQLite fecha automaticamente