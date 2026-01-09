# Configuração do CLP Delta AX-3 - EtherNet/IP Scanner

## Configuração no DIADesigner-AX

### 1. Adicionar Módulo EtherNet/IP Scanner

1. Abra o projeto no DIADesigner-AX
2. Na árvore do projeto, clique com botão direito em "Communication"
3. Selecione "Add Module" → "EtherNet/IP Scanner"
4. Configure IP do scanner (PLC): Exemplo: 192.168.0.100

### 2. Adicionar Device Remoto (PC Adapter)

1. Clique com botão direito no módulo "EtherNet/IP Scanner"
2. Selecione "Add Device" → "Generic EtherNet/IP Device"
3. Configure parâmetros:

```
Nome: PC_Industrial
Vendor ID: 0 (Generic)
Device Type: 12 (Communication Adapter)
Product Code: 0
IP Address: 192.168.0.13
```

### 3. Configurar Conexão

**Connection Parameters:**
```
Connection Type: Exclusive Owner
Transport Class: Class 3
RPI (Requested Packet Interval): 50 ms
Timeout Multiplier: 4
```

**Assembly Instances:**

| Direction | Name | Instance | Size (bytes) |
|-----------|------|----------|--------------|
| Input (T→O) | PC to PLC | 100 | 32 |
| Output (O→T) | PLC to PC | 101 | 32 |
| Configuration | Config | 102 | 0 |

**Observação:** 
- **Input (T→O)** = Target to Originator = PC → PLC
- **Output (O→T)** = Originator to Target = PLC → PC

### 4. Mapeamento de I/O

#### PLC → PC (Assembly 101 - Output):
```
Variável PLC          | Offset | Tipo | Bytes
----------------------|--------|------|-------
PLC_Word0             | 0      | WORD | 2
PLC_Word1             | 2      | WORD | 2
PLC_Word2             | 4      | WORD | 2
PLC_Word3             | 6      | WORD | 2
PLC_Int4              | 8      | INT  | 2
PLC_Int5              | 10     | INT  | 2
PLC_Int6              | 12     | INT  | 2
PLC_Int7              | 14     | INT  | 2
PLC_Real8             | 16     | REAL | 4
PLC_Real9             | 20     | REAL | 4
PLC_Real10            | 24     | REAL | 4
PLC_Real11            | 28     | REAL | 4
----------------------+--------+------+-------
TOTAL:                                 32 bytes
```

#### PC → PLC (Assembly 100 - Input):
```
Variável PLC          | Offset | Tipo | Bytes
----------------------|--------|------|-------
PC_Int0               | 0      | INT  | 2
PC_Int1               | 2      | INT  | 2
PC_Int2               | 4      | INT  | 2
PC_Int3               | 6      | INT  | 2
PC_Int4               | 8      | INT  | 2
PC_Int5               | 10     | INT  | 2
PC_Int6               | 12     | INT  | 2
PC_Int7               | 14     | INT  | 2
PC_Int8               | 16     | INT  | 2
PC_Int9               | 18     | INT  | 2
PC_Int10              | 20     | INT  | 2
PC_Int11              | 22     | INT  | 2
PC_Int12              | 24     | INT  | 2
PC_Int13              | 26     | INT  | 2
PC_Int14              | 28     | INT  | 2
PC_Int15              | 30     | INT  | 2
----------------------+--------+------+-------
TOTAL:                                 32 bytes
```

### 5. Byte Order

**CRÍTICO:** Configure Byte Order como **Little Endian** (LC)

```
Word Order: Little Endian
Byte Order: Little Endian
```

Isso garante compatibilidade com a estrutura C/C++ do adapter Windows.

### 6. Validação

Após compilar e baixar para o PLC:

1. Vá em "Online Mode"
2. Abra "I/O Mapping"
3. Localize o dispositivo "PC_Industrial"
4. Status deve mostrar:
   - **Green (Running)**: Comunicação OK
   - **Red (Timeout)**: PC não respondendo
   - **Yellow (Connecting)**: Estabelecendo conexão

### 7. Monitoramento em Tempo Real

No DIADesigner, você pode monitorar:
- Connection Status
- I/O Data (Assembly 100 e 101)
- Statistics (packets sent/received)
- Errors (timeout count, resync)

### 8. Troubleshooting

**Problema: Timeout constante**
- Verificar IP do PC (deve ser 192.168.0.13)
- Verificar se opener_adapter.exe está rodando
- Verificar firewall do Windows

**Problema: Dados não atualizam**
- Verificar RPI (pode estar muito rápido, tentar 100ms)
- Verificar Assembly instances (devem ser 100, 101, 102)
- Verificar tamanho exato (32 bytes)

**Problema: Dados corrompidos**
- Verificar Byte Order (deve ser Little Endian)
- Verificar pragma pack(1) no C++
- Validar sizeof(struct) == 32

### 9. Configuração de Rede do PC

**IP Estático:**
```
IP Address: 192.168.0.13
Subnet Mask: 255.255.255.0
Gateway: 192.168.0.1 (ou vazio)
```

**Firewall:**
- Liberar porta TCP 2222 (EtherNet/IP explicit)
- Liberar porta UDP 2222 (EtherNet/IP implicit)
- Liberar IP do PLC totalmente (recomendado)

### 10. Exemplo de Código Ladder (PLC)

```
(* Enviar dados para PC *)
LD TRUE
MOV 1234, PLC_Word0
MOV 5678, PLC_Word1
MOV -100, PLC_Int4
MOV 25.5, PLC_Real8

(* Receber comandos do PC *)
LD PC_Int0 = 1  (* START command *)
SET M0  (* Liga motor *)

LD PC_Int1 = 1  (* STOP command *)
RST M0  (* Desliga motor *)
```

---

## Resumo Rápido

```yaml
Scanner (PLC): 192.168.0.100
Adapter (PC):  192.168.0.13
Connection:    Exclusive Owner, Class 3
RPI:           50ms
Assembly In:   100 (32 bytes) - PC→PLC
Assembly Out:  101 (32 bytes) - PLC→PC
Assembly Cfg:  102 (0 bytes)
Endianness:    Little Endian
```

---

## Referências

- [Delta DIADesigner Manual](https://www.deltaww.com)
- [EtherNet/IP Specification](https://www.odva.org)
- [OpENer GitHub](https://github.com/EIPStackGroup/OpENer)
