"""
Módulo de Configuração Centralizada
Carrega configurações do arquivo .env ou usa valores padrão
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Carregar .env se existir
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    load_dotenv(env_path)
    print(f"✓ Configurações carregadas de: {env_path}")
else:
    print(f"⚠ Arquivo .env não encontrado. Usando valores padrão.")
    print(f"  Copie .env.example para .env para customizar configurações.")

# =============================================================================
# CONFIGURAÇÕES DE REDE
# =============================================================================

class NetworkConfig:
    """Configurações de rede do sistema"""
    
    # C++ Adapter (Socket Bridge Local)
    ADAPTER_HOST = os.getenv('ADAPTER_HOST', '127.0.0.1')
    ADAPTER_PORT = int(os.getenv('ADAPTER_PORT', '9000'))
    
    # Servidor Web Flask
    WEB_HOST = os.getenv('WEB_HOST', '0.0.0.0')
    WEB_PORT = int(os.getenv('WEB_PORT', '5000'))
    
    # PLC Delta AX-3 (para uso futuro com OpENer)
    PLC_IP = os.getenv('PLC_IP', '192.168.0.100')
    ADAPTER_NETWORK_IP = os.getenv('ADAPTER_NETWORK_IP', '192.168.0.13')

# =============================================================================
# CONFIGURAÇÕES DE COMUNICAÇÃO
# =============================================================================

class CommConfig:
    """Configurações de comunicação e timing"""
    
    # Taxa de polling (ms)
    POLLING_RATE_MS = int(os.getenv('POLLING_RATE_MS', '100'))
    
    # Intervalo do watchdog (ms)
    WATCHDOG_INTERVAL_MS = int(os.getenv('WATCHDOG_INTERVAL_MS', '500'))
    
    # Timeout de conexão (segundos)
    CONNECTION_TIMEOUT_SEC = int(os.getenv('CONNECTION_TIMEOUT_SEC', '5'))
    
    # Delay para reconexão (segundos)
    RECONNECT_DELAY_SEC = int(os.getenv('RECONNECT_DELAY_SEC', '2'))

# =============================================================================
# CONFIGURAÇÕES DO SISTEMA
# =============================================================================

class SystemConfig:
    """Configurações gerais do sistema"""
    
    # Debug mode
    DEBUG = os.getenv('DEBUG', 'False').lower() in ('true', '1', 'yes')
    
    # Log level
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO').upper()

# =============================================================================
# CONFIGURAÇÕES DE IA (OPCIONAL)
# =============================================================================

class AIConfig:
    """Configurações para integração com IA"""
    
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
    GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
    
    @property
    def has_gemini(self):
        return bool(self.GEMINI_API_KEY)
    
    @property
    def has_groq(self):
        return bool(self.GROQ_API_KEY)

# =============================================================================
# INSTÂNCIAS GLOBAIS
# =============================================================================

network = NetworkConfig()
comm = CommConfig()
system = SystemConfig()
ai = AIConfig()

# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def print_config():
    """Imprime configuração atual"""
    print("\n" + "=" * 60)
    print("  CONFIGURAÇÃO DO SISTEMA")
    print("=" * 60)
    print(f"\n[REDE]")
    print(f"  C++ Adapter:     {network.ADAPTER_HOST}:{network.ADAPTER_PORT}")
    print(f"  Servidor Web:    {network.WEB_HOST}:{network.WEB_PORT}")
    print(f"  PLC IP:          {network.PLC_IP}")
    print(f"  Adapter IP Rede: {network.ADAPTER_NETWORK_IP}")
    
    print(f"\n[COMUNICAÇÃO]")
    print(f"  Polling:         {comm.POLLING_RATE_MS} ms")
    print(f"  Watchdog:        {comm.WATCHDOG_INTERVAL_MS} ms")
    print(f"  Timeout:         {comm.CONNECTION_TIMEOUT_SEC} s")
    print(f"  Reconexão Delay: {comm.RECONNECT_DELAY_SEC} s")
    
    print(f"\n[SISTEMA]")
    print(f"  Debug:           {system.DEBUG}")
    print(f"  Log Level:       {system.LOG_LEVEL}")
    
    print(f"\n[IA]")
    print(f"  Gemini:          {'Configurado' if ai.has_gemini else 'Não configurado'}")
    print(f"  Groq:            {'Configurado' if ai.has_groq else 'Não configurado'}")
    
    print("=" * 60 + "\n")

def validate_config():
    """Valida configurações básicas"""
    errors = []
    
    # Validar porta
    if not (1024 <= network.ADAPTER_PORT <= 65535):
        errors.append(f"ADAPTER_PORT inválida: {network.ADAPTER_PORT}")
    
    if not (1024 <= network.WEB_PORT <= 65535):
        errors.append(f"WEB_PORT inválida: {network.WEB_PORT}")
    
    # Validar timings
    if comm.POLLING_RATE_MS < 10:
        errors.append(f"POLLING_RATE_MS muito baixo: {comm.POLLING_RATE_MS}")
    
    if comm.WATCHDOG_INTERVAL_MS < 100:
        errors.append(f"WATCHDOG_INTERVAL_MS muito baixo: {comm.WATCHDOG_INTERVAL_MS}")
    
    if errors:
        print("\n⚠ ERROS DE CONFIGURAÇÃO:")
        for error in errors:
            print(f"  - {error}")
        return False
    
    return True

# =============================================================================
# INICIALIZAÇÃO
# =============================================================================

if __name__ == "__main__":
    # Teste de configuração
    print_config()
    
    if validate_config():
        print("✓ Configuração válida")
    else:
        print("✗ Configuração inválida - corrija os erros acima")
