"""
Watchdog Script - EtherNet/IP
Incrementa valor de watchdog a cada 500ms para monitorar conexão
"""

from eip_client import EIPClient
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    print("=" * 60)
    print("  WATCHDOG - ETHERNET/IP AX-3")
    print("=" * 60)
    print("Este script incrementa o watchdog a cada 500ms")
    print("Use Ctrl+C para parar")
    print("=" * 60)
    print()
    
    # Configuração
    WATCHDOG_INDEX = 15  # Último INT do array PC→PLC
    INCREMENT_INTERVAL = 0.5  # 500ms
    RECONNECT_DELAY = 2.0  # 2 segundos entre tentativas de reconexão
    
    # Inicializa cliente com auto-reconnect
    client = EIPClient(host='127.0.0.1', port=9000, auto_reconnect=True)
    
    watchdog_value = 0
    consecutive_failures = 0
    
    print("Conectando ao C++ Adapter...")
    if not client.connect():
        print("❌ Falha na conexão inicial. Tentando novamente...")
    
    try:
        last_increment = time.time()
        
        while True:
            current_time = time.time()
            
            # Incrementar watchdog a cada 500ms
            if current_time - last_increment >= INCREMENT_INTERVAL:
                # Tentar reconectar se desconectado
                if not client.connected:
                    logging.warning("Desconectado. Tentando reconectar...")
                    if client.connect():
                        watchdog_value = 0  # Reset ao reconectar
                        consecutive_failures = 0
                    else:
                        consecutive_failures += 1
                        time.sleep(RECONNECT_DELAY)
                        continue
                
                # Incrementar watchdog (com overflow em 32767)
                watchdog_value = (watchdog_value + 1) % 32768
                
                # Enviar para o PLC
                success = client.write_int(WATCHDOG_INDEX, watchdog_value)
                
                if success:
                    print(f"✓ Watchdog[{WATCHDOG_INDEX}] = {watchdog_value:5d}  ", end='')
                    
                    # Tentar ler dados do PLC para monitoramento
                    plc_data = client.read_plc_data()
                    if plc_data:
                        word0 = plc_data['words'][0]
                        real0 = plc_data['reals'][0]
                        print(f"| PLC: WORD[0]={word0:5d}, REAL[8]={real0:6.2f}")
                    else:
                        print("| PLC: (sem dados)")
                    
                    consecutive_failures = 0
                else:
                    consecutive_failures += 1
                    logging.error(f"❌ Falha ao enviar watchdog (tentativa {consecutive_failures})")
                    
                    if consecutive_failures >= 5:
                        logging.warning("Múltiplas falhas detectadas. Forçando reconexão...")
                        client.connected = False
                        consecutive_failures = 0
                
                last_increment = current_time
            
            # Pequeno sleep para não consumir 100% CPU
            time.sleep(0.01)
    
    except KeyboardInterrupt:
        print("\n\n" + "=" * 60)
        print("Watchdog interrompido pelo usuário (Ctrl+C)")
        print(f"Último valor do watchdog: {watchdog_value}")
        print("=" * 60)
    
    except Exception as e:
        logging.error(f"ERRO CRÍTICO: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\nEncerrando conexão...")
        client.close()
        print("Conexão fechada. Watchdog finalizado.")

if __name__ == "__main__":
    main()
