# 🔧 Sistema de Configuração Centralizada

## ✅ O que foi criado?

Um sistema completo para gerenciar todas as configurações de rede e IPs em um único lugar, facilitando manutenções e replicações do sistema.

---

## 📂 Arquivos Criados

### 1. **`.env.example`** - Template de configuração
Arquivo modelo com TODAS as configurações disponíveis e comentários explicativos.

### 2. **`config.py`** - Módulo de configuração Python
Carrega automaticamente as variáveis do `.env` e fornece acesso fácil:
```python
from config import network, comm, system

print(network.PLC_IP)        # IP do PLC
print(network.WEB_PORT)      # Porta do servidor web
print(comm.POLLING_RATE_MS)  # Taxa de polling
```

### 3. **`CONFIG_GUIDE.md`** - Guia completo
Documentação detalhada com exemplos de uso e troubleshooting.

### 4. **`configurar_ips.bat`** ⭐ **MAIS FÁCIL!**
Script interativo que pergunta os valores e cria o `.env` automaticamente.

---

## 🚀 Como Usar (3 opções)

### Opção 1: Script Interativo (RECOMENDADO) ⭐

```bash
# Execute o configurador
configurar_ips.bat
```

O script vai perguntar:
- IP do PLC Delta AX-3
- IP deste PC na rede
- Porta do servidor web
- Outras configurações

E criar automaticamente o arquivo `.env` !

### Opção 2: Manual Simples

```bash
# 1. Copiar template
copy .env.example .env

# 2. Editar com Notepad
notepad .env

# 3. Salvar e pronto!
```

### Opção 3: Direto no Código

Se não criar `.env`, o sistema usa valores padrão automaticamente.

---

## 📋 Principais Configurações

### IPs que você pode mudar:

| O que é | Variável | Padrão | Onde usar |
|---------|----------|--------|-----------|
| IP do PLC | `PLC_IP` | `192.168.0.100` | Quando trocar PLC |
| IP do PC | `ADAPTER_NETWORK_IP` | `192.168.0.13` | Replicar em outro PC |
| Porta Web | `WEB_PORT` | `5000` | Se porta ocupada |

### Timings que você pode ajustar:

| O que é | Variável | Padrão | Quando mudar |
|---------|----------|--------|--------------|
| Taxa de atualização | `POLLING_RATE_MS` | `100ms` | Performance |
| Watchdog | `WATCHDOG_INTERVAL_MS` | `500ms` | Requisito PLC |

---

## 💡 Exemplos Práticos

### Exemplo 1: Replicar sistema em outro PC

```bash
# No PC novo:
1. Copie a pasta EthernetIP
2. Execute: configurar_ips.bat
3. Digite novos IPs quando perguntado
4. Pronto!
```

### Exemplo 2: Trocar PLC (novo IP)

```bash
# Edite .env:
PLC_IP=192.168.0.200   # ← Mude aqui

# Reinicie:
iniciar_sistema.bat
```

### Exemplo 3: Usar outra porta web

```bash
# Edite .env:
WEB_PORT=8080   # ← Mude aqui

# Agora acesse: http://localhost:8080
```

---

## ✅ Validar Configuração

```bash
# Ver todas as configurações carregadas:
python config.py
```

Vai mostrar:
```
============================================================
  CONFIGURAÇÃO DO SISTEMA
============================================================

[REDE]
  C++ Adapter:     127.0.0.1:9000
  Servidor Web:    0.0.0.0:5000
  PLC IP:          192.168.0.100
  ...
```

---

## 🔄 Arquivos Atualizados

Os seguintes arquivos **JÁ FORAM MODIFICADOS** para usar automaticamente o `config.py`:

✅ **`eip_client.py`** - Lê IPs do config  
✅ **`web_app.py`** - Lê porta e host do config  
✅ **`main.py`** - Usa config automaticamente  
✅ **`watchdog.py`** - Usa config automaticamente  

**Você não precisa editar nenhum arquivo .py!**  
Só configure o `.env` e tudo funciona!

---

## 📝 Resumo

**Antes:**
- Tinha que editar vários arquivos `.py`
- Difícil replicar em outro PC
- Risco de esquecer algum IP

**Agora:**
- ✅ **1 arquivo único** (`.env`)
- ✅ **Script interativo** (`configurar_ips.bat`)
- ✅ **Mudanças instantâneas** (só reiniciar)
- ✅ **Sem editar código Python**

---

## 🎯 Próximos Passos

1. **Configure agora:**
   ```bash
   configurar_ips.bat
   ```

2. **Valide:**
   ```bash
   python config.py
   ```

3. **Use:**
   ```bash
   iniciar_sistema.bat
   ```

**Pronto! Sistema configurado e funcionando! 🚀**
