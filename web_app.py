"""
Web Application - EtherNet/IP AX-3 Interface
Flask server para monitoramento e controle via EtherNet/IP
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from eip_client import EIPClient
import threading
import time

# Importar configurações
try:
    from config import network, comm
    USE_CONFIG = True
except ImportError:
    USE_CONFIG = False

app = Flask(__name__, static_folder='static')
CORS(app)

# Instância global do cliente EIP (usa config se disponível)
eip = EIPClient()  # Agora usa config.py automaticamente
operation_lock = threading.Lock()

# Estado de conexão
connection_status = {
    'connected': False,
    'last_check': None,
    'error': None,
    'adapter_running': False
}

# Cache dos últimos dados recebidos
last_plc_data = {
    'words': [0, 0, 0, 0],
    'ints': [0, 0, 0, 0],
    'reals': [0.0, 0.0, 0.0, 0.0],
    'timestamp': None
}

def ensure_connection():
    """Garante conexão ativa com C++ Adapter"""
    try:
        if eip.connected:
            return True
        
        if eip.connect():
            connection_status['connected'] = True
            connection_status['error'] = None
            connection_status['last_check'] = time.time()
            print("✅ [EIP] Conexão estabelecida com C++ Adapter")
            return True
        else:
            connection_status['connected'] = False
            connection_status['error'] = "Falha ao conectar"
            return False
    except Exception as e:
        connection_status['connected'] = False
        connection_status['error'] = str(e)
        return False

def data_polling_thread():
    """Thread para polling contínuo de dados do PLC"""
    global last_plc_data
    
    # Define o intervalo de polling com base na configuração
    polling_interval = comm.POLLING_RATE_MS / 1000.0 if USE_CONFIG else 0.1

    while True:
        try:
            with operation_lock:
                if not eip.connected:
                    ensure_connection()
                
                if eip.connected:
                    data = eip.read_plc_data()
                    if data:
                        last_plc_data = data.copy()
                        last_plc_data['timestamp'] = time.time()
                        connection_status['adapter_running'] = True
                    else:
                        # Sem dados, mas conectado
                        connection_status['adapter_running'] = False
                
                connection_status['last_check'] = time.time()
        
        except Exception as e:
            connection_status['connected'] = False
            connection_status['error'] = str(e)
            connection_status['adapter_running'] = False
        
        time.sleep(polling_interval)

# Iniciar thread de polling
polling_thread = threading.Thread(target=data_polling_thread, daemon=True)
polling_thread.start()

# ==================== ROTAS DA API ====================

@app.route('/')
def index():
    """Servir página principal"""
    return send_from_directory('static', 'index.html')

@app.route('/api/status', methods=['GET'])
def get_status():
    """Retorna status da conexão"""
    return jsonify(connection_status)

@app.route('/api/data/all', methods=['GET'])
def get_all_data():
    """Retorna todos os dados PLC → PC"""
    try:
        return jsonify({
            'success': True,
            'data': last_plc_data,
            'age_ms': int((time.time() - last_plc_data.get('timestamp', 0)) * 1000) if last_plc_data.get('timestamp') else None
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/word/read', methods=['POST'])
def read_word():
    """Lê um WORD específico (índice 0-3)
    Body: {"index": 0}
    """
    try:
        data = request.get_json()
        index = int(data.get('index', 0))
        
        if not (0 <= index < 4):
            return jsonify({'error': 'Índice deve ser 0-3'}), 400
        
        value = last_plc_data['words'][index]
        
        return jsonify({
            'success': True,
            'index': index,
            'value': value,
            'timestamp': last_plc_data.get('timestamp')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/int/read', methods=['POST'])
def read_int():
    """Lê um INT específico do PLC (índice 0-3)
    Body: {"index": 0}
    """
    try:
        data = request.get_json()
        index = int(data.get('index', 0))
        
        if not (0 <= index < 4):
            return jsonify({'error': 'Índice deve ser 0-3'}), 400
        
        value = last_plc_data['ints'][index]
        
        return jsonify({
            'success': True,
            'index': index,
            'value': value,
            'timestamp': last_plc_data.get('timestamp')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/real/read', methods=['POST'])
def read_real():
    """Lê um REAL específico (índice 0-3)
    Body: {"index": 0}
    """
    try:
        data = request.get_json()
        index = int(data.get('index', 0))
        
        if not (0 <= index < 4):
            return jsonify({'error': 'Índice deve ser 0-3'}), 400
        
        value = last_plc_data['reals'][index]
        
        return jsonify({
            'success': True,
            'index': index,
            'value': round(value, 2),
            'timestamp': last_plc_data.get('timestamp')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/pc_to_plc/write', methods=['POST'])
def write_int_array():
    """Escreve array completo PC → PLC (16 INTs)
    Body: {"values": [100, 200, ...]}
    """
    try:
        data = request.get_json()
        values = data.get('values', [])
        
        if len(values) != 16:
            return jsonify({'error': 'Array deve ter 16 valores'}), 400
        
        with operation_lock:
            if not ensure_connection():
                return jsonify({'error': 'Falha ao conectar ao C++ Adapter'}), 503
            
            if eip.write_pc_data(values):
                return jsonify({
                    'success': True,
                    'message': f'16 INTs escritos com sucesso',
                    'values': values
                })
            else:
                return jsonify({'error': 'Falha ao enviar dados'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/pc_to_plc/write_single', methods=['POST'])
def write_single_int():
    """Escreve um único INT no array PC → PLC
    Body: {"index": 0, "value": 1234}
    """
    try:
        data = request.get_json()
        index = int(data.get('index', 0))
        value = int(data.get('value', 0))
        
        if not (0 <= index < 16):
            return jsonify({'error': 'Índice deve ser 0-15'}), 400
        
        if not (-32768 <= value <= 32767):
            return jsonify({'error': 'Valor deve ser INT16 (-32768 a 32767)'}), 400
        
        with operation_lock:
            if not ensure_connection():
                return jsonify({'error': 'Falha ao conectar ao C++ Adapter'}), 503
            
            if eip.write_int(index, value):
                return jsonify({
                    'success': True,
                    'index': index,
                    'value': value,
                    'message': f'INT[{index}] = {value}'
                })
            else:
                return jsonify({'error': 'Falha ao enviar dados'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== CONTROLE SIMPLES ====================

@app.route('/api/control/start', methods=['POST'])
def control_start():
    """Comando de START (escreve INT[0] = 1)"""
    try:
        with operation_lock:
            if not ensure_connection():
                return jsonify({'error': 'Falha ao conectar'}), 503
            
            if eip.write_int(0, 1):
                return jsonify({'success': True, 'message': 'START enviado (INT[0]=1)'})
            else:
                return jsonify({'error': 'Falha ao enviar comando'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/control/stop', methods=['POST'])
def control_stop():
    """Comando de STOP (escreve INT[1] = 1)"""
    try:
        with operation_lock:
            if not ensure_connection():
                return jsonify({'error': 'Falha ao conectar'}), 503
            
            if eip.write_int(1, 1):
                return jsonify({'success': True, 'message': 'STOP enviado (INT[1]=1)'})
            else:
                return jsonify({'error': 'Falha ao enviar comando'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/control/reset', methods=['POST'])
def control_reset():
    """RESET - zera todos os comandos PC→PLC"""
    try:
        with operation_lock:
            if not ensure_connection():
                return jsonify({'error': 'Falha ao conectar'}), 503
            
            zeros = [0] * 16
            if eip.write_pc_data(zeros):
                return jsonify({'success': True, 'message': 'Todos os comandos resetados'})
            else:
                return jsonify({'error': 'Falha ao resetar'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check do servidor"""
    return jsonify({
        'server': 'running',
        'eip_connected': eip.connected,
        'adapter_running': connection_status.get('adapter_running', False),
        'last_data_age_ms': int((time.time() - last_plc_data.get('timestamp', 0)) * 1000) if last_plc_data.get('timestamp') else None
    })

if __name__ == '__main__':
    # Porta configurável
    web_port = network.WEB_PORT if USE_CONFIG else 5000
    web_host = network.WEB_HOST if USE_CONFIG else '0.0.0.0'
    
    print("=" * 60)
    print("  SERVIDOR WEB ETHERNET/IP - INTERFACE AX-3")
    print("=" * 60)
    print(f"URL: http://localhost:{web_port}")
    print(f"C++ Adapter: {eip.host}:{eip.port}")
    print("-" * 60)
    print("IMPORTANTE: Certifique-se que opener_adapter.exe está rodando!")
    print("-" * 60)
    print("Aguardando conexão com o C++ Adapter...")
    print()
    
    # Tentar conexão inicial
    if ensure_connection():
        print("✅ Conectado ao C++ Adapter")
    else:
        print("⚠ C++ Adapter não conectado. Aguardando...")
    
    print()
    print(f"Servidor iniciado. Acesse: http://localhost:{web_port}")
    print("Pressione Ctrl+C para parar")
    print("=" * 60)
    
    app.run(host=web_host, port=web_port, debug=False, threaded=True)
