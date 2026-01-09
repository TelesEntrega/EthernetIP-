========================================================================
          APLICAÇÃO ETHERNET/IP - DELTA AX-3
========================================================================

VISÃO GERAL:
Esta aplicação implementa comunicação EtherNet/IP entre o PLC Delta AX-3
(configurado como Scanner) e um PC Windows (configurado como Adapter).

ARQUITETURA DE TRÊS CAMADAS:
1. C++ Adapter     → Comunicação EtherNet/IP com o PLC
2. Socket Bridge   → TCP local (127.0.0.1:9000) para troca de dados
3. Python + Flask  → Lógica de negócio e interface web

========================================================================
ESTRUTURA DE PASTAS:
========================================================================
EthernetIP/
  ├── cpp_adapter/           # Código C++ do EtherNet/IP Adapter
  │   ├── main.cpp           # Aplicação principal
  │   ├── data_structures.h  # Definição das estruturas de dados
  │   ├── socket_bridge.h    # Header do bridge TCP
  │   ├── socket_bridge.cpp  # Implementação do bridge
  │   ├── CMakeLists.txt     # Configuração de build
  │   └── README_BUILD.md    # Instruções de compilação
  │
  ├── eip_client.py          # Cliente Python para socket bridge
  ├── main.py                # Script de teste (leitura/escrita)
  ├── watchdog.py            # Watchdog (incremento a cada 500ms)
  ├── web_app.py             # Servidor web Flask
  ├── requirements.txt       # Dependências Python
  ├── iniciar_sistema.bat    # Script de inicialização automática
  ├── COMO_INSTALAR.txt      # Guia de instalação
  ├── clp_config.md          # Configuração do AX-3
  └── README.txt             # Este arquivo

========================================================================
MAPEAMENTO DE DADOS (EXATO):
========================================================================

PLC → PC (Assembly 101 - 32 bytes):
  Offset  | Tipo  | Qtd | Descrição
  --------|-------|-----|---------------------------
  0-7     | WORD  | 4   | Valores unsigned 16-bit
  8-15    | INT   | 4   | Valores signed 16-bit  
  16-31   | REAL  | 4   | Valores float 32-bit

PC → PLC (Assembly 100 - 32 bytes):
  Offset  | Tipo  | Qtd | Descrição
  --------|-------|-----|---------------------------
  0-31    | INT   | 16  | Array de 16 valores signed 16-bit

ENDIANNESS: Little-endian (padrão Windows e AX-3 configurado)
ALINHAMENTO: sem padding (#pragma pack 1)

========================================================================
COMO USAR:
========================================================================

1. COMPILAR C++ ADAPTER (primeira vez apenas)
   Ver instruções em: cpp_adapter/README_BUILD.md
   OU consulte COMO_INSTALAR.txt

2. INSTALAR DEPENDÊNCIAS PYTHON
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt

3. INICIAR SISTEMA COMPLETO
   Opção A - Script automático:
     > iniciar_sistema.bat
   
   Opção B - Manual (2 terminais):
     Terminal 1: cd cpp_adapter\build\bin\Release && opener_adapter.exe
     Terminal 2: python web_app.py

4. ACESSAR INTERFACE WEB
   http://localhost:5000

========================================================================
SCRIPTS PYTHON:
========================================================================

main.py
  - Script de teste para validar comunicação
  - Lê dados PLC→PC (WORDs, INTs, REALs)
  - Escreve dados PC→PLC (array de 16 INTs)
  - Uso: python main.py

watchdog.py
  - Incrementa watchdog (INT[15]) a cada 500ms
  - Monitora conexão continuamente
  - Auto-reconnect em caso de falha
  - Uso: python watchdog.py

web_app.py
  - Servidor Flask com interface web
  - API REST para leitura/escrita
  - Polling automático de dados do PLC
  - Uso: python web_app.py

eip_client.py
  - Classe Python para comunicação com C++ Adapter
  - Struct packing/unpacking automático
  - Métodos: read_plc_data(), write_pc_data(), write_int()
  - Uso: import eip_client

========================================================================
API REST (web_app.py):
========================================================================

GET  /api/status              - Status da conexão
GET  /api/data/all            - Todos os dados PLC→PC
POST /api/word/read           - Ler WORD específico (índice 0-3)
POST /api/int/read            - Ler INT do PLC (índice 0-3)
POST /api/real/read           - Ler REAL específico (índice 0-3)
POST /api/pc_to_plc/write     - Escrever array completo (16 INTs)
POST /api/pc_to_plc/write_single - Escrever INT individual (índice 0-15)
POST /api/control/start       - Comando START (INT[0]=1)
POST /api/control/stop        - Comando STOP (INT[1]=1)
POST /api/control/reset       - Reset (zera todos os INT)

========================================================================
CONFIGURAÇÃO DO AX-3:
========================================================================

No DIADesigner-AX, configure:
1. Adicione módulo "EtherNet/IP Scanner"
2. Adicione device remoto: "Generic EtherNet/IP Device"
3. Configure conexão:
   - IP Address: 192.168.0.13 (IP do PC)
   - Connection Type: Exclusive Owner
   - RPI: 50 ms
4. Assemblies:
   - Input (T→O): Instance 100, Size 32 bytes
   - Output (O→T): Instance 101, Size 32 bytes
   - Configuration: Instance 102, Size 0 bytes
5. Compile e baixe para o PLC

Ver clp_config.md para detalhes completos.

========================================================================
VERSÃO ATUAL:
========================================================================
- Versão: 1.0 (Standalone - sem OpENer)
- Data: Janeiro 2026
- Status: Simulação de dados (para teste sem PLC real)

OBSERVAÇÃO IMPORTANTE:
Esta versão usa dados SIMULADOS no C++ adapter.
Para comunicação REAL com o AX-3, será necessário integrar
a biblioteca OpENer (https://github.com/EIPStackGroup/OpENer).

Ver cpp_adapter/README_BUILD.md seção "OpENer Integration" para
instruções de integração com o PLC real.

========================================================================
NOTAS TÉCNICAS:
========================================================================
- Porta TCP Socket Bridge: 9000 (localhost)
- Polling Rate Python: 10 Hz (100ms)
- Watchdog Increment: 500ms
- Estruturas: Little-endian, sem padding
- Tamanho exato: 32 bytes cada Assembly
- Overflow INT16: -32768 a +32767

========================================================================
