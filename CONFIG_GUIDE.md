# 📝 Guia de Configuração

Este sistema usa um arquivo `.env` para centralizar todas as configurações de rede e parâmetros do sistema.

## 🚀 Configuração Rápida

### Passo 1: Criar arquivo de configuração

```bash
# Copie o template
copy .env.example .env
```

### Passo 2: Editar configurações

Abra o arquivo `.env` em um editor de texto e ajuste os valores:

```ini
# Exemplo: Alterar IP do PLC
PLC_IP=192.168.0.150

# Exemplo: Alterar porta do servidor web
WEB_PORT=8080

# Exemplo: Alterar intervalo do watchdog
WATCHDOG_INTERVAL_MS=1000
```

### Passo 3: Reiniciar o sistema

As alterações serão aplicadas ao reiniciar:
```bash
iniciar_sistema.bat
```

---

## 📋 Configurações Disponíveis

### 🌐 Configurações de Rede

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `ADAPTER_HOST` | IP do C++ Adapter (socket local) | `127.0.0.1` |
| `ADAPTER_PORT` | Porta do socket bridge | `9000` |
| `WEB_HOST` | Interface do servidor web | `0.0.0.0` |
| `WEB_PORT` | Porta do servidor web | `5000` |
| `PLC_IP` | IP do Delta AX-3 na rede | `192.168.0.100` |
| `ADAPTER_NETWORK_IP` | IP do PC na rede industrial | `192.168.0.13` |

### ⚙️ Configurações de Comunicação

| Variável | Descrição | Padrão | Unidade |
|----------|-----------|--------|---------|
| `POLLING_RATE_MS` | Taxa de atualização Python | `100` | ms |
| `WATCHDOG_INTERVAL_MS` | Intervalo do watchdog | `500` | ms |
| `CONNECTION_TIMEOUT_SEC` | Timeout de conexão | `5` | s |
| `RECONNECT_DELAY_SEC` | Delay para reconexão | `2` | s |

### 🔧 Configurações do Sistema

| Variável | Descrição | Valores | Padrão |
|----------|-----------|---------|--------|
| `DEBUG` | Modo debug | `True/False` | `False` |
| `LOG_LEVEL` | Nível de log | `DEBUG/INFO/WARNING/ERROR` | `INFO` |

---

## 💡 Casos de Uso Comuns

### Replicar para outro PC

1. Copie a pasta `EthernetIP` inteira
2. Edite `.env` com os novos IPs:
   ```ini
   PLC_IP=192.168.1.100
   ADAPTER_NETWORK_IP=192.168.1.50
   ```
3. Configure o IP da placa de rede do PC como `192.168.1.50`
4. Execute `setup_industrial.bat`

### Manutenção: Trocar PLC

Se o PLC foi trocado e tem novo IP:

1. Edite `.env`:
   ```ini
   PLC_IP=192.168.0.200  # Novo IP do PLC
   ```
2. Reinicie o sistema

### Usar porta diferente (web)

Se a porta 5000 está ocupada:

1. Edite `.env`:
   ```ini
   WEB_PORT=8080
   ```
2. Acesse: `http://localhost:8080`

### Debug avançado

Para ver logs detalhados:

1. Edite `.env`:
   ```ini
   DEBUG=True
   LOG_LEVEL=DEBUG
   ```
2. Reinicie e observe logs no console

---

## 🔍 Verificar Configuração Atual

Execute o módulo de configuração para ver os valores carregados:

```bash
python config.py
```

Saída esperada:
```
============================================================
  CONFIGURAÇÃO DO SISTEMA
============================================================

[REDE]
  C++ Adapter:     127.0.0.1:9000
  Servidor Web:    0.0.0.0:5000
  PLC IP:          192.168.0.100
  Adapter IP Rede: 192.168.0.13

[COMUNICAÇÃO]
  Polling:         100 ms
  Watchdog:        500 ms
  ...
```

---

## ⚠️ Notas Importantes

1. **Sempre reinicie** após editar `.env`
2. **IPs válidos**: Formato `xxx.xxx.xxx.xxx`
3. **Portas válidas**: Entre `1024` e `65535`
4. **Backup**: Mantenha cópia do `.env` funcionando
5. **Não commitar**: `.env` está no `.gitignore` (use `.env.example` como referência)

---

## 🛠️ Troubleshooting

**Erro: "Arquivo .env não encontrado"**
- Execute: `copy .env.example .env`

**Configuração não é aplicada**
- Reinicie o sistema completamente
- Verifique se não há espaços extras nas variáveis

**Porta já em uso**
- Altere `WEB_PORT` ou `ADAPTER_PORT` no `.env`

**Não conecta no PLC**
- Verifique `PLC_IP` e `ADAPTER_NETWORK_IP`
- Ping no PLC: `ping 192.168.0.100`
- Confira configuração da placa de rede do PC

---

## 📞 Integração com Código

O módulo `config.py` é importado automaticamente:

```python
from config import network, comm, system

# Acessar configurações
print(f"PLC IP: {network.PLC_IP}")
print(f"Polling: {comm.POLLING_RATE_MS}ms")
print(f"Debug: {system.DEBUG}")
```

Todos os arquivos principais já usam este sistema:
- ✅ `eip_client.py`
- ✅ `web_app.py`
- ✅ `main.py`
- ✅ `watchdog.py`
