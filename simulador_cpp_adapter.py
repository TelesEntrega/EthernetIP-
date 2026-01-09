"""
SIMULADOR C++ ADAPTER - Python Puro
Simula o C++ Adapter para testes sem precisar compilar!
"""

import socket
import struct
import time
import threading
from datetime import datetime

# Estruturas de dados (mesmas do C++)
PLC_TO_PC_FORMAT = '<4H4h4f'  # PLC → PC: 4 WORDs, 4 INTs, 4 REALs
PC_TO_PLC_FORMAT = '<16h'      # PC → PLC: 16 INTs

class SimuladorAdapter:
    def __init__(self, host='127.0.0.1', port=9000):
        self.host = host
        self.port = port
        self.running = False
        self.server_socket = None
        self.client_socket = None
        
        # Dados simulados PLC → PC
        self.counter = 0
        self.plc_to_pc = {
            'words': [0, 1000, 2000, 3000],
            'ints': [-100, 200, -300, 400],
            'reals': [25.5, 75.3, 100.0, 50.25]
        }
        
        # Dados recebidos PC → PLC
        self.pc_to_plc = [0] * 16
        
    def start(self):
        """Inicia o servidor simulado"""
        self.running = True
        
        # Criar socket servidor
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(1)
        
        print("=" * 60)
        print("  SIMULADOR C++ ADAPTER - EtherNet/IP")
        print("=" * 60)
        print(f"Listening on {self.host}:{self.port}")
        print("Aguardando conexão do Python client...")
        print()
        
        # Aceitar conexão
        try:
            self.client_socket, addr = self.server_socket.accept()
            self.client_socket.setblocking(False)
            print(f"✓ Python client conectado: {addr}")
            print()
            print("=" * 60)
            print("  SIMULAÇÃO ATIVA - Dados sendo enviados")
            print("=" * 60)
            print()
            
            # Iniciar threads
            send_thread = threading.Thread(target=self.send_loop, daemon=True)
            receive_thread = threading.Thread(target=self.receive_loop, daemon=True)
            
            send_thread.start()
            receive_thread.start()
            
            # Manter vivo
            while self.running:
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\n\nEncerrando simulador...")
        finally:
            self.stop()
    
    def send_loop(self):
        """Envia dados PLC → PC a cada 50ms"""
        last_send = time.time()
        
        while self.running and self.client_socket:
            try:
                now = time.time()
                
                # Enviar a cada 50ms (20 Hz)
                if now - last_send >= 0.05:
                    # Atualizar dados simulados
                    self.update_simulated_data()
                    
                    # Empacotar dados
                    data = struct.pack(
                        PLC_TO_PC_FORMAT,
                        *self.plc_to_pc['words'],
                        *self.plc_to_pc['ints'],
                        *self.plc_to_pc['reals']
                    )
                    
                    # Enviar (com tratamento de erro Windows)
                    try:
                        self.client_socket.sendall(data)
                        last_send = now
                    except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError) as e:
                        # Conexão perdida - normal
                        if self.running:
                            print(f"Conexão perdida: {e}")
                        break
                    
                time.sleep(0.01)
                
            except Exception as e:
                if self.running:
                    print(f"Erro inesperado ao enviar: {e}")
                time.sleep(0.1)  # Pausa antes de tentar novamente
    
    def receive_loop(self):
        """Recebe dados PC → PLC"""
        while self.running and self.client_socket:
            try:
                data = self.client_socket.recv(32)
                
                if len(data) == 0:
                    # Cliente desconectou gracefully
                    if self.running:
                        print("Cliente encerrou conexão")
                    break
                    
                if len(data) == 32:
                    # Desempacotar
                    self.pc_to_plc = list(struct.unpack(PC_TO_PLC_FORMAT, data))
                    
                    # Log (a cada 10 recepções para não poluir)
                    if self.counter % 10 == 0:
                        timestamp = datetime.now().strftime("%H:%M:%S")
                        print(f"[{timestamp}] ← PC→PLC recebido: {self.pc_to_plc[:4]}... (primeiros 4)")
                
                time.sleep(0.01)
                
            except BlockingIOError:
                # Normal (non-blocking socket)
                time.sleep(0.01)
            except (ConnectionResetError, ConnectionAbortedError, OSError) as e:
                # Conexão perdida - normal
                if self.running:
                    print(f"Conexão encerrada: {type(e).__name__}")
                break
            except Exception as e:
                if self.running:
                    print(f"Erro inesperado ao receber: {e}")
                time.sleep(0.1)
    
    def update_simulated_data(self):
        """Atualiza dados simulados (simula PLC)"""
        self.counter += 1
        
        # Incrementar WORD[0] como contador
        self.plc_to_pc['words'][0] = self.counter % 65536
        
        # Variar um INT
        self.plc_to_pc['ints'][0] = int(-100 + (self.counter % 200))
        
        # Variar um REAL (simular temperatura)
        import math
        self.plc_to_pc['reals'][0] = 25.0 + math.sin(self.counter / 20) * 5.0
        
        # Log a cada 50 atualizações
        if self.counter % 50 == 0:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] → PLC→PC enviando: WORD[0]={self.plc_to_pc['words'][0]}, "
                  f"INT[4]={self.plc_to_pc['ints'][0]}, REAL[8]={self.plc_to_pc['reals'][0]:.2f}")
    
    def stop(self):
        """Para o simulador"""
        self.running = False
        
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        
        print("\nSimulador encerrado.")

if __name__ == "__main__":
    print("\n")
    print("🔧 SIMULADOR C++ ADAPTER")
    print("Este script simula o C++ Adapter para testes sem compilar!")
    print("\nPressione Ctrl+C para parar")
    print("\n")
    
    simulator = SimuladorAdapter()
    simulator.start()
