# 🔍 DIAGNÓSTICO: Por Que o Erro "Invalid O->T size" Persiste?

## ❌ Situação Atual

Apesar de ter configurado os assemblies para 32 bytes no ISPSoft, os logs continuam mostrando:
```
Extended Status: Invalid O->T size. (16#127)
```

## 🔎 Checklist de Verific

ação Completo

### ✅ 1. Verificar Configuração no OpENer (C++)

**Status:** ✅ **CORRETO**

No `main.cpp`, os assemblies estão configurados corretamente:
```cpp
CreateAssemblyObject(100, g_assembly_data_100, 32); // T->O (Adapter->PLC)
CreateAssemblyObject(101, g_assembly_data_101, 32); // O->T (PLC->Adapter)
CreateAssemblyObject(102, nullptr, 0);              // Config

ConfigureExclusiveOwnerConnectionPoint(0, 101, 100, 102);
```

### ⚠️ 2. Verificar ISPSoft - Aba "Connections"

**IMPORTANTE:** Verifique **EXATAMENTE** essas configurações:

#### Scanner to Target (Output) - O→T
- **O→T Size (bytes)**: **32** ← DEVE SER EXATAMENTE 32
- **Proxy config size (bytes)**: **0**
- **Target config size (bytes)**: **0**
- **Connection type**: **Point to Point**

#### Target to Scanner (Input) - T→O  
- **T→O Size (bytes)**: **32** ← DEVE SER EXATAMENTE 32
- **Connection type**: **Multicast** (ou Point to Point)

### ⚠️ 3. Verificar ISPSoft - Aba "Connection Path Settings"

**CRÍTICO:** Você marcou "User-defined path" ou "Automatically generated path"?

Se estiver em **"Automatically generated path"**, o ISPSoft pode estar usando tamanhos padrão incorretos!

#### Solução:
1. Marque **"User-defined path"**
2. No campo **"Connection Path"**, digite:
   ```
   20 04 24 00 2C 00 2C 00
   ```
   Ou simplesmente deixe em branco e veja se o ISPSoft auto-preenche

### ⚠️ 4. Verificar Assembly Instances

No ISPSoft, **CONFIRME** que os números de instância estão corretos:

| Type | Instance Number | Size |
|------|----------------|------|
| Consuming Assembly (O→T) | **101** | **32** |
| Producing Assembly (T→O) | **100** | **32** |
| Configuration | **102** | **0** |

**NOTA:** NÃO use 16#65, 16#64, etc. Use os números decimais: **100, 101, 102**

### ⚠️ 5. Verificar "Automatically generated path"

Se você viu nas imagens anteriores que há campos como:
```
Class ID: 16# 4
Instance ID: 16# 0
Attribute ID: 16# 3
```

Isso pode estar **sobrescrevendo** suas configurações de assembly!

#### Solução:
1. Vá em **"Connection Path Settings"**
2. **Desmarque** "Automatically generated path"
3. Marque **"User-defined path"**
4. Configure manualmente o Connection Path

### ⚠️ 6. Limpar Cache do PLC

Às vezes o PLC mantém configurações antigas em cache:

1. **Pare** o PLC (STOP)
2. **Aguarde 5 segundos**
3. Faça **Download** do projeto novamente
4. Coloque em **RUN**
5. Aguarde **15 segundos** (o PLC precisa de tempo para estabelecer a conexão)

### ⚠️ 7. Verificar Configuração de Tamanho por Parâmetro

Alguns PLCs Delta têm uma aba adicional chamada **"User-Defined Parameters"** onde você pode configurar tamanhos manualmente.

Procure por:
- `Input_Size` → deve ser **32**
- `Output_Size` → deve ser **32**
- `Configuration_Size` → deve ser **0**

---

## 🎯 Teste Definitivo

Faça o seguinte teste para confirmar se o problema é no ISPSoft ou no OpENer:

### Teste 1: Wireshark

1. Instale o **Wireshark** (se ainda não tiver)
2. Inicie a captura na interface de rede **Ethernet** (192.168.0.247)
3. Aplique o filtro: `cip`
4. Coloque o PLC em RUN
5. Procure por pacotes **"Forward Open"** do PLC
6. Verifique os campos:
   - `O→T Connection Size`: deve mostrar o tamanho que o **PLC está solicitando**
   - Se for diferente de 32, o problema está no **ISPSoft**
   - Se for 32, o problema está no **OpENer**

### Teste 2: Log Detalhado do OpENer

Adicione debug no `main.cpp`:

```cpp
EipStatus ApplicationInitialization(void) {
    std::cout << "Creating Assembly 100 with size: " << sizeof(g_assembly_data_100) << std::endl;
    CreateAssemblyObject(ASSEMBLY_INSTANCE_INPUT, g_assembly_data_100, sizeof(g_assembly_data_100));
    
    std::cout << "Creating Assembly 101 with size: " << sizeof(g_assembly_data_101) << std::endl;
    CreateAssemblyObject(ASSEMBLY_INSTANCE_OUTPUT, g_assembly_data_101, sizeof(g_assembly_data_101));
    
    std::cout << "Creating Assembly 102 with size: 0" << std::endl;
    CreateAssemblyObject(ASSEMBLY_INSTANCE_CONFIG, nullptr, 0);
    
    std::cout << "Configuring Exclusive Owner with: Output=101, Input=100, Config=102" << std::endl;
    ConfigureExclusiveOwnerConnectionPoint(0, ASSEMBLY_INSTANCE_OUTPUT, ASSEMBLY_INSTANCE_INPUT, ASSEMBLY_INSTANCE_CONFIG);
    
    return kEipStatusOk;
}
```

Recompile e rode. Se imprimir `32` para Assembly 100 e 101, o OpENer está correto.

---

## 📋 Resumo de Ações

1. ✅ Verifique aba **"Connections"**: O→T e T→O devem ser **32**
2. ⚠️ Desmarque **"Automatically generated path"** e use **"User-defined path"**
3. ⚠️ Verifique os números de instância: **100, 101, 102** (não hexadecimal)
4. ⚠️ Limpe o cache do PLC (STOP → Download → RUN)
5. 🔍 Use **Wireshark** para confirmar o tamanho solicitado pelo PLC
6. 🔍 Adicione **debug** no OpENer para confirmar os tamanhos

---

## 💡 Causa Mais Provável

Baseado na sua configuração e nos logs, a causa mais provável é:

**O ISPSoft está usando "Automatically generated path" e ignorando suas configurações manuais de tamanho de assembly.**

**Solução:** Mude para **"User-defined path"** e configure manualmente o Connection Path.
