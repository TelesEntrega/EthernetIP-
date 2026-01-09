# Diagnóstico de Conexão EtherNet/IP

## Status Atual (12:36)

### ✅ Conexões TCP Estabelecidas
```
TCP    192.168.0.247:44818    192.168.0.200:61280    ESTABLISHED
TCP    192.168.0.247:63854    192.168.0.200:1217     ESTABLISHED
```

### ❌ Problemas Identificados

1. **Python Bridge Desconectado**
   - Dashboard mostra "Desconectado" e "Adapter: Offline"
   - Isso significa que o `eip_client.py` não está conectado ao C++ adapter

2. **Electronic Keying Provavelmente Incorreto**
   - Vendor ID, Device Type, Product Code, Major/Minor revision devem corresponder

## 🔧 Ações Necessárias

### 1. Verificar Electronic Keying no ISPSoft

No ISPSoft, vá na aba **"General"** (que você mostrou):

- **Vendor ID**: 1
- **Device type**: 1  
- **Product code**: 1
- **Major revision**: 1
- **Minor revision**: 1

**⚠️ IMPORTANTE:** Desmarque **TODOS** os "Check match":
- [ ] Vendor ID - Check match
- [ ] Device type - Check match
- [ ] Product code - Check match
- [ ] Major revision - Check match
- [ ] Minor revision - Check match

Isso permite que o PLC conecte sem validar o Electronic Key.

### 2. Verificar Connection Type

Vá na aba **"Connections"** no ISPSoft e verifique:
- **Connection Type**: **Exclusive Owner** ou **Input Only**
- **RPI**: 50 (ms)
- **Input Assembly**: 101 (32 bytes) - O→T (do PLC para o Adapter)
- **Output Assembly**: 100 (32 bytes) - T→O (do Adapter para o PLC)
- **Config Assembly**: 102 (0 bytes)

### 3. Verificar Assemblies

Vá na aba **"Assemblies"** e confirme:

| Assembly | Instance | Size | Direction |
|----------|----------|------|-----------|
| Input    | 101      | 32   | O→T       |
| Output   | 100      | 32   | T→O       |
| Config   | 102      | 0    | -         |

## 🎯 Próximo Passo

Após fazer essas alterações:
1. **Salvar** o projeto
2. **Download** para o PLC
3. Colocar em **RUN**
4. Aguardar 10 segundos
5. Verificar o dashboard em `http://localhost:5000`
