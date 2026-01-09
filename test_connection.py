"""
Test de Conexão EtherNet/IP
Verifica se o C++ Adapter está acessível
"""

import socket

def test_connection():
    print("=" * 60)
    print("  TESTE DE CONEXÃO - C++ ADAPTER")
    print("=" * 60)
    print()
    
    host = '127.0.0.1'
    port = 9000
    
    print(f"Tentando conectar em {host}:{port}...")
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        
        sock.connect((host, port))
        print("✓ SUCESSO: C++ Adapter está rodando e aceitando conexões!")
        
        sock.close()
        print("\nConexão fechada.")
        return True
        
    except socket.timeout:
        print("✗ TIMEOUT: C++ Adapter não respondeu em 3 segundos")
        print("\nVerifique:")
        print("  1. O executável opener_adapter.exe está rodando?")
        print("  2. Vá até: cpp_adapter\\build\\bin\\Release\\")
        print("  3. Execute: opener_adapter.exe")
        return False
        
    except ConnectionRefusedError:
        print("✗ CONEXÃO RECUSADA: C++ Adapter não está rodando")
        print("\nPara iniciar o C++ Adapter:")
        print("  1. Abra um terminal")
        print("  2. cd cpp_adapter\\build\\bin\\Release")
        print("  3. .\\opener_adapter.exe")
        return False
        
    except Exception as e:
        print(f"✗ ERRO: {e}")
        return False

if __name__ == "__main__":
    test_connection()
    print()
    input("Pressione Enter para sair...")
