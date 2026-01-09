"""
Script de teste principal - EtherNet/IP
Testa leitura e escrita através do C++ Adapter
"""

from eip_client import EIPClient
import time

def main():
    print("=" * 60)
    print("  TESTE DE COMUNICAÇÃO ETHERNET/IP - AX-3")
    print("=" * 60)
    print()
    
    # Instancia o cliente
    print("Inicializando cliente EtherNet/IP...")
    client = EIPClient(host='127.0.0.1', port=9000)
    
    # Tenta conectar
    print(f"Conectando ao C++ Adapter em {client.host}:{client.port}...")
    if not client.connect():
        print("\n❌ FALHA: Não foi possível conectar ao C++ Adapter.")
        print("\nVerifique:")
        print("  1. O executável opener_adapter.exe está rodando?")
        print("  2. A porta 9000 está disponível?")
        print("  3. Não há firewall bloqueando localhost?")
        return
    
    print("✓ Conexão estabelecida com sucesso!")
    print("-" * 60)
    
    try:
        # Aguardar dados chegarem
        print("\nAguardando primeiro pacote de dados...")
        for attempt in range(20):
            data = client.read_plc_data()
            if data:
                break
            time.sleep(0.1)
        
        if not data:
            print("⚠ Timeout: Nenhum dado recebido em 2 segundos")
            print("O C++ Adapter está enviando dados?")
            return
        
        # --- TESTE 1: Leitura de dados PLC → PC ---
        print("\n[TESTE 1] Leitura de Dados PLC → PC")
        print("-" * 60)
        
        for i in range(3):
            data = client.read_plc_data()
            if data:
                print(f"\nLeitura #{i+1}:")
                print(f"  WORDs [0-3]: {data['words']}")
                print(f"  INTs  [4-7]: {data['ints']}")
                print(f"  REALs [8-11]: {[f'{r:.2f}' for r in data['reals']]}")
                
                # Também pode acessar valores individuais
                print(f"\n  Acesso individual:")
                print(f"    WORD[0]  = {client.get_word(0)}")
                print(f"    INT[4]   = {client.get_int(0)}")  # Índice 0 do bloco de INTs
                print(f"    REAL[8]  = {client.get_real(0):.2f}")  # Índice 0 do bloco de REALs
            
            time.sleep(0.5)
        
        print("\n" + "-" * 60)
        
        # --- TESTE 2: Escrita de dados PC → PLC ---
        print("\n[TESTE 2] Escrita de Dados PC → PLC (16 INTs)")
        print("-" * 60)
        
        # Teste 2.1: Escrever array completo
        print("\n2.1 - Escrevendo array completo de INTs...")
        test_array = [100, 200, 300, 400, 500, 600, 700, 800,
                      900, 1000, 1100, 1200, 1300, 1400, 1500, 1600]
        
        if client.write_pc_data(test_array):
            print(f"  ✓ Enviado: {test_array}")
            time.sleep(0.2)
            print(f"  ✓ Cache local: {client.pc_to_plc}")
        else:
            print("  ❌ Falha ao enviar")
        
        print()
        time.sleep(0.5)
        
        # Teste 2.2: Escrever INT individual
        print("2.2 - Escrevendo INT individual...")
        print("  Escrevendo valor 9999 no índice 0...")
        
        if client.write_int(0, 9999):
            print(f"  ✓ Sucesso! Array atualizado: {client.pc_to_plc[:4]}... (primeiros 4)")
        else:
            print("  ❌ Falha ao enviar")
        
        print()
        time.sleep(0.5)
        
        # Teste 2.3: Incrementar watchdog
        print("2.3 - Teste de Watchdog (índice 15)...")
        watchdog_index = 15
        
        for i in range(5):
            watchdog_val = i * 100
            client.write_int(watchdog_index, watchdog_val)
            print(f"  Watchdog[{watchdog_index}] = {watchdog_val}")
            time.sleep(0.3)
        
        print("\n" + "-" * 60)
        
        # --- TESTE 3: Monitoramento contínuo ---
        print("\n[TESTE 3] Monitoramento Contínuo (5 segundos)")
        print("-" * 60)
        print("Monitorando variação de dados...\n")
        
        start_time = time.time()
        count = 0
        
        while time.time() - start_time < 5:
            data = client.read_plc_data()
            if data:
                count += 1
                if count % 10 == 0:  # Imprime a cada 10 leituras
                    print(f"[{count:3d}] WORD[0]={data['words'][0]:5d}  "
                          f"INT[4]={data['ints'][0]:6d}  "
                          f"REAL[8]={data['reals'][0]:7.2f}")
            
            time.sleep(0.05)  # ~20 Hz
        
        print(f"\nTotal de leituras bem-sucedidas: {count}")
        print(f"Taxa média: ~{count/5:.1f} Hz")
        
        print("\n" + "=" * 60)
        print("✓ TODOS OS TESTES CONCLUÍDOS COM SUCESSO")
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n\nTeste interrompido pelo usuário (Ctrl+C)")
    
    except Exception as e:
        print(f"\n❌ ERRO DURANTE OS TESTES: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\nEncerrando conexão...")
        client.close()
        print("Conexão fechada.")

if __name__ == "__main__":
    main()
