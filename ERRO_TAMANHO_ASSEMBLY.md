# 🚨 ERRO CRÍTICO ENCONTRADO - Tamanho de Assembly Inválido

## Erro do CLP

```
Extended Status: Invalid O->T size. (16#127)
```

**Significado:** O **tamanho do Assembly 101** (O→T, PLC para Adapter) está **incorreto** no ISPSoft.

---

## ⚠️ CAUSA RAIZ

O OpENer está oferecendo **32 bytes** para o Assembly 101, mas o ISPSoft está configurado com um valor diferente (provavelmente 0 ou outro número).

---

## ✅ SOLUÇÃO URGENTE

### Passo 1: Abrir ISPSoft - Aba "Assemblies"

No ISPSoft, vá até a configuração do EtherNet/IP Scanner e abra a aba **"Assemblies"**.

### Passo 2: Configurar os 3 Assemblies Corretamente

**CONFIGURAÇÃO EXATA:**

| Assembly Type | Instance | Size (bytes) | Direction | Descrição |
|---------------|----------|--------------|-----------|-----------|
| **Input (O→T)** | **101** | **32** | PLC → Adapter | Dados do PLC para o PC |
| **Output (T→O)** | **100** | **32** | Adapter → PLC | Dados do PC para o PLC |
| **Config** | **102** | **0** | - | Configuração (vazio) |

### Passo 3: Verificar na Aba "Connections"

Certifique-se de que está assim:

- **Input Assembly Instance**: **101**
- **Input Size**: **32 bytes**
- **Output Assembly Instance**: **100**
- **Output Size**: **32 bytes**
- **Config Assembly Instance**: **102**
- **Config Size**: **0 bytes**

### Passo 4: Salvar e Fazer Download

1. **Salvar** o projeto (Ctrl+S)
2. F **Download** para o CLP
3. Colocar em **RUN**
4. Aguardar 10 segundos

---

## 🎯 Verificação Esperada

Após a correção:

- Os erros **"Invalid O->T size"** devem **parar** de aparecer no log
- A conexão EtherNet/IP deve ser **estabelecida**
- O dashboard em `http://localhost:5000` deve mostrar **"Conectado"**
- Dados do PLC devem aparecer no Assembly 101

---

## 📊 Estrutura de Dados

### Assembly 101 (PLC → PC) - 32 bytes
```
4 WORDs (uint16)    = 8 bytes
4 INTs (int16)      = 8 bytes
4 REALs (float32)   = 16 bytes
                    --------
TOTAL               = 32 bytes
```

### Assembly 100 (PC → PLC) - 32 bytes
```
16 INTs (int16)     = 32 bytes
```

---

## ⚡ Por Que Este Erro Aconteceu?

O OpENer **registrou** os assemblies com 32 bytes cada:

```cpp
// No main.cpp
CreateAssemblyObject(ASSEMBLY_INSTANCE_INPUT, g_assembly_data_100, sizeof(g_assembly_data_100));  // 32 bytes
CreateAssemblyObject(ASSEMBLY_INSTANCE_OUTPUT, g_assembly_data_101, sizeof(g_assembly_data_101)); // 32 bytes
CreateAssemblyObject(ASSEMBLY_INSTANCE_CONFIG, nullptr, 0);                                        // 0 bytes
```

Mas o **ISPSoft** está configurado com um tamanho diferente (provavelmente 0 ou outro valor padrão), causando a rejeição.

---

## 🔧 Próximos Passos

1. Corrija os tamanhos de assembly no ISPSoft conforme tabela acima
2. Faça download para o CLP
3. Verifique o dashboard em `http://localhost:5000`
4. Se ainda houver problemas, capture um **novo log** do CLP após a correção
