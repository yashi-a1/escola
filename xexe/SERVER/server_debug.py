# SERVER/debug_server.py
import sys
import os
import traceback

try:
    # Adiciona o diretório atual ao path
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    print("=== DEBUG SERVER ===")
    print(f"Python: {sys.version}")
    print(f"Current dir: {os.getcwd()}")
    print(f"Files in SERVER: {os.listdir('.')}")
    
    # Tenta importar server_main
    print("\nTrying to import server_main...")
    import server_main
    
    print("SUCCESS: server_main imported!")
    
    # Tenta executar
    print("\nTrying to run server_main.main()...")
    server_main.main()
    
except Exception as e:
    print(f"\nERROR: {e}")
    print("\nTRACEBACK:")
    traceback.print_exc()
    
input("\nPress Enter to exit...")