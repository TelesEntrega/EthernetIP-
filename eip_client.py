"""
EtherNet/IP Client - Python Bridge
Comunicação via Socket TCP com C++ Adapter
"""

import socket
import struct
import time
import logging
from typing import Optional, Tuple, List

# Importar configurações
try:
    from config import network, comm
    USE_CONFIG = True
except ImportError:
    USE_CONFIG = False
    print("⚠ Módulo config não encontrado. Usando valores padrão.")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class EIPClient:
    """
    Cliente Python para comunicação com C++ EtherNet/IP Adapter via socket local.
    
    Estruturas de dados (Little-endian):
    - PLC → PC: 4 WORDs (H), 4 INTs (h), 4 REALs (f) = 32 bytes
    - PC → PLC: 16 INTs (h) = 32 bytes
    """
    
    # Formatos struct (little-endian '<')
    PLC_TO_PC_FORMAT = '<4H4h4f'  # 4 uint16, 4 int16, 4 float
    PC_TO_PLC_FORMAT = '<16h'      # 16 int16
    
    def __init__(self, host=None, port=None, auto_reconnect=True):
        """
        Inicializa o cliente EtherNet/IP.
        
        Args:
            host: IP do servidor C++ (padrão: do config.py ou localhost)
            port: Porta TCP (padrão: do config.py ou 9000)
            auto_reconnect: Reconectar automaticamente em caso de falha
        """
        # Usar configurações do config.py se disponível
        if USE_CONFIG:
            self.host = host or network.ADAPTER_HOST
            self.port = port or network.ADAPTER_PORT
        else:
            self.host = host or '127.0.0.1'
            self.port = port or 9000
            
        self.auto_reconnect = auto_reconnect
        self.socket: Optional[socket.socket] = None
        self.connected = False
        
        # Dados recebidos do PLC
        self.plc_to_pc = {
            'words': [0, 0, 0, 0],
            'ints': [0, 0, 0, 0],
            'reals': [0.0, 0.0, 0.0, 0.0]
        }
        
        # Dados a enviar para o PLC
        self.pc_to_plc = [0] * 16  # 16 INTs
        
        logging.info(f"Cliente EIP inicializado: {host}:{port}")
    
    def connect(self) -> bool:
        """
        Conecta ao servidor C++ adapter.
        
        Returns:
            True se conectado com sucesso
        """
        try:
            if self.socket:
                self.close()
            
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(2.0)  # Timeout de 2 segundos (bloqueante)
            
            logging.info(f"Conectando a {self.host}:{self.port}...")
            self.socket.connect((self.host, self.port))
            
            # Manter socket bloqueante mas com timeout
            # NÃO usar setblocking(False) - causa problemas no Windows
            
            self.connected = True
            logging.info("✓ Conectado ao C++ Adapter")
            return True
            
        except socket.timeout:
            logging.error("Timeout ao conectar. O C++ adapter está rodando?")
            self.connected = False
            return False
        except ConnectionRefusedError:
            logging.error("Conexão recusada. Inicie o C++ adapter primeiro.")
            self.connected = False
            return False
        except Exception as e:
            logging.error(f"Erro ao conectar: {e}")
            self.connected = False
            return False
    
    def read_plc_data(self) -> Optional[dict]:
        """
        Recebe dados do PLC (via C++ adapter).
        
        Returns:
            Dicionário com 'words', 'ints', 'reals' ou None se falhar
        """
        if not self.connected:
            if self.auto_reconnect:
                self.connect()
            return None
        
        try:
            # Receber 32 bytes
            data = self.socket.recv(32)
            
            if len(data) == 0:
                # Servidor desconectou
                logging.warning("C++ Adapter desconectou")
                self.connected = False
                return None
            
            if len(data) != 32:
                logging.warning(f"Dados incompletos: {len(data)} bytes")
                return None
            
            # Desempacotar dados
            unpacked = struct.unpack(self.PLC_TO_PC_FORMAT, data)
            
            # Separar em categorias
            self.plc_to_pc = {
                'words': list(unpacked[0:4]),   # 4 WORDs
                'ints': list(unpacked[4:8]),    # 4 INTs
                'reals': list(unpacked[8:12])   # 4 REALs
            }
            
            return self.plc_to_pc
            
        except socket.timeout:
            # Timeout esperando dados (normal)
            return None
        except struct.error as e:
            logging.error(f"Erro ao desempacotar dados: {e}")
            return None
        except Exception as e:
            logging.error(f"Erro ao receber dados: {e}")
            self.connected = False
            return None
    
    def write_pc_data(self, int_array: List[int]) -> bool:
        """
        Envia dados para o PLC (via C++ adapter).
        
        Args:
            int_array: Lista com 16 valores INT (int16)
            
        Returns:
            True se enviado com sucesso
        """
        if not self.connected:
            if self.auto_reconnect:
                self.connect()
            return False
        
        if len(int_array) != 16:
            logging.error(f"Array deve ter exatamente 16 INTs, recebido: {len(int_array)}")
            return False
        
        try:
            # Validar limites INT16 (-32768 a 32767)
            for i, val in enumerate(int_array):
                if not (-32768 <= val <= 32767):
                    logging.warning(f"Valor {val} no índice {i} fora do range INT16, será truncado")
            
            # Empacotar 16 INTs
            data = struct.pack(self.PC_TO_PLC_FORMAT, *int_array)
            
            # Enviar
            self.socket.sendall(data)
            self.pc_to_plc = int_array.copy()
            
            return True
            
        except Exception as e:
            logging.error(f"Erro ao enviar dados: {e}")
            self.connected = False
            return False
    
    def write_int(self, index: int, value: int) -> bool:
        """
        Escreve um único INT no array PC→PLC.
        
        Args:
            index: Índice (0-15)
            value: Valor INT16
            
        Returns:
            True se enviado com sucesso
        """
        if not (0 <= index < 16):
            logging.error(f"Índice inválido: {index} (deve ser 0-15)")
            return False
        
        self.pc_to_plc[index] = value
        return self.write_pc_data(self.pc_to_plc)
    
    def get_word(self, index: int) -> Optional[int]:
        """Retorna um WORD específico (0-3)"""
        if 0 <= index < 4:
            return self.plc_to_pc['words'][index]
        return None
    
    def get_int(self, index: int) -> Optional[int]:
        """Retorna um INT específico do PLC (0-3)"""
        if 0 <= index < 4:
            return self.plc_to_pc['ints'][index]
        return None
    
    def get_real(self, index: int) -> Optional[float]:
        """Retorna um REAL específico (0-3)"""
        if 0 <= index < 4:
            return self.plc_to_pc['reals'][index]
        return None
    
    def close(self):
        """Fecha a conexão"""
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
            finally:
                self.socket = None
                self.connected = False
                logging.info("Conexão fechada")
    
    def __enter__(self):
        """Suporte a context manager (with statement)"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Cleanup ao sair do context manager"""
        self.close()
    
    def __del__(self):
        """Cleanup ao destruir objeto"""
        self.close()


if __name__ == "__main__":
    # Teste básico
    print("=== TESTE DO CLIENTE EIP ===\n")
    
    with EIPClient() as client:
        if not client.connected:
            print("ERRO: Não foi possível conectar ao C++ Adapter")
            print("Certifique-se de que opener_adapter.exe está rodando!")
            exit(1)
        
        print("Conectado! Recebendo dados...\n")
        
        for i in range(10):
            # Ler dados do PLC
            data = client.read_plc_data()
            if data:
                print(f"[{i+1}] PLC → PC:")
                print(f"  WORDs: {data['words']}")
                print(f"  INTs : {data['ints']}")
                print(f"  REALs: {[f'{r:.2f}' for r in data['reals']]}")
                
                # Enviar dados para o PLC
                test_data = [i*10 + j for j in range(16)]
                if client.write_pc_data(test_data):
                    print(f"  Enviado PC→PLC: {test_data[:4]}... (primeiros 4)")
                
                print()
            
            time.sleep(1)
    
    print("Teste concluído!")
