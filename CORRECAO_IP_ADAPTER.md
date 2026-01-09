# CORREÇÃO URGENTE - IP do Adapter

## ❌ Problema Encontrado

Você configurou o **Target IP** no ISPSoft como **192.168.0.13**, mas o OpENer está rodando em **192.168.0.247** (IP real do seu PC).

## ✅ Conexão Detectada

O CLP (IP: **192.168.0.200**) JÁ ESTÁ tentando conectar:
```
TCP    192.168.0.247:44818    192.168.0.200:51699    ESTABLISHED
```

Isso significa que a conexão física está OK e o firewall está permitindo!

## 🔧 Como Corrigir no ISPSoft

### Passo 1: Abrir Configuração do EtherNet/IP Scanner

1. No ISPSoft, vá em **EtherNet/IP Scanner** (já aberto na sua tela)
2. Clique no módulo **EtherNet/IP** na árvore

### Passo 2: Alterar o IP Address

Na aba **"General"** ou **"Connections"**:

- **ALTERE o IP de:**
  ```
  192 . 168 . 0 . 13    ❌ INCORRETO
  ```

- **PARA:**
  ```
  192 . 168 . 0 . 247   ✅ CORRETO (IP do seu PC)
  ```

### Passo 3: Verificar Outras Configurações

Mantenha:
- **Assembly Input (T→O):** 100 (32 bytes)
- **Assembly Output (O→T):** 101 (32 bytes)  
- **RPI:** 50ms
- **Connection Type:** Exclusive Owner

### Passo 4: Download e RUN

1. Salve o projeto (**Ctrl+S**)
2. Faça **Download** para o CLP
3. Coloque em **RUN**

## ⚠️ Por Que 192.168.0.13 Não Funciona?

O IP **192.168.0.13** foi mencionado no `clp_config.md` como **EXEMPLO** de IP que o Adapter deveria ter. 

Mas o OpENer **não pode escolher** o IP - ele usa automaticamente o IP configurado na placa de rede do Windows (Ethernet), que no seu caso é **192.168.0.247**.

## 🎯 Resultado Esperado

Após a correção, o erro **"Adapter not Respond"** deve desaparecer e a comunicação começará imediatamente!

O dashboard web em `http://localhost:5000` mostrará os dados do PLC em tempo real.
