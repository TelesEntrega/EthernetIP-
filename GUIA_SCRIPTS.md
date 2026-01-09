# 🚀 Guia de Inicialização - Scripts Batch

## 📂 Scripts Disponíveis

O sistema agora possui **scripts organizados numericamente** para facilitar o uso:

### 1️⃣ **`1_INSTALACAO_COMPLETA.bat`** - Instalação do Zero

**Quando usar:**
- ✅ Primeira instalação em um PC novo
- ✅ Reinstalação completa
- ✅ Após formatação
- ✅ Configuração em outra máquina

**O que faz:**
1. ✅ Verifica Python instalado
2. ✅ Configura IPs (chama `configurar_ips.bat`)
3. ✅ Tenta compilar C++ Adapter (se tiver Visual Studio)
4. ✅ Cria ambiente virtual Python
5. ✅ Instala todas as dependências
6. ✅ Valida configuração
7. ✅ Mostra status final

**Como usar:**
```bash
# Simplesmente execute:
1_INSTALACAO_COMPLETA.bat

# O script vai guiar você por todos os passos
```

---

### 2️⃣ **`2_INICIAR.bat`** - Inicialização Rápida

**Quando usar:**
- ✅ Uso diário do sistema
- ✅ Depois de instalação completa
- ✅ Reiniciar após configurar IPs
- ✅ Inicialização rápida

**O que faz:**
1. ✅ Verifica se tudo está instalado
2. ✅ Inicia C++ Adapter (nova janela)
3. ✅ Aguarda 3 segundos
4. ✅ Inicia Python + Web Server
5. ✅ Mostra URL de acesso

**Como usar:**
```bash
# Execute diariamente:
2_INICIAR.bat

# Acesse: http://localhost:5000
```

---

## 🔄 Fluxo Completo de Uso

### Primeira Vez (PC Novo):

```
1️⃣ Execute: 1_INSTALACAO_COMPLETA.bat
   └─> Instala tudo automaticamente
   
2️⃣ Execute: 2_INICIAR.bat
   └─> Sistema rodando!
   
3️⃣ Acesse: http://localhost:5000
   └─> Interface web pronta
```

### Uso Diário:

```
1️⃣ Execute: 2_INICIAR.bat
   └─> Sistema inicia em segundos
   
2️⃣ Acesse: http://localhost:5000
   └─> Pronto para usar!
```

---

## 🛠️ Scripts Auxiliares

Além dos principais, você tem:

| Script | Função |
|--------|--------|
| `configurar_ips.bat` | Configurar/reconfigurar IPs |
| `setup_industrial.bat` | Setup Python (antigo, use o 1_) |
| `iniciar_sistema.bat` | Iniciar (antigo, use o 2_) |

**Recomendação:** Use os scripts numerados (1_ e 2_) para maior clareza.

---

## ✅ Checklist de Instalação

### Primeira Instalação:

- [ ] Python 3.10+ instalado
- [ ] Visual Studio 2019+ (para C++)
- [ ] Execute `1_INSTALACAO_COMPLETA.bat`
- [ ] Configure IPs quando solicitado
- [ ] Aguarde compilação (se possível)
- [ ] Verifique instalação bem-sucedida
- [ ] Execute `2_INICIAR.bat` para testar

### Replicar em Outro PC:

- [ ] Copie pasta `EthernetIP` completa
- [ ] Execute `1_INSTALACAO_COMPLETA.bat`
- [ ] Configure novos IPs
- [ ] Compile C++ se necessário
- [ ] Execute `2_INICIAR.bat`

---

## 🎯 Cenários Comuns

### Cenário 1: Instalação Limpa

```bash
# 1. Baixou o projeto
1_INSTALACAO_COMPLETA.bat

# 2. Sistema instalado
2_INICIAR.bat
```

### Cenário 2: Trocar IPs

```bash
# 1. Reconfigurar
configurar_ips.bat

# 2. Reiniciar
2_INICIAR.bat
```

### Cenário 3: Atualizar Python

```bash
# 1. Reinstalar
1_INSTALACAO_COMPLETA.bat

# 2. Iniciar
2_INICIAR.bat
```

### Cenário 4: Compilar C++ Depois

```bash
# 1. Siga: cpp_adapter\README_BUILD.md
# 2. Depois de compilar:
2_INICIAR.bat
```

---

## ⚠️ Troubleshooting

### Erro: "Python não encontrado"

**Solução:**
```bash
# 1. Instale Python 3.10+
# 2. Marque "Add to PATH" na instalação
# 3. Execute novamente:
1_INSTALACAO_COMPLETA.bat
```

### Erro: "C++ Adapter não encontrado"

**Soluções:**

**Opção A:** Compilar com Visual Studio
```bash
# Abra Developer Command Prompt for VS
cd cpp_adapter
mkdir build && cd build
cmake .. -G "Visual Studio 16 2019" -A x64
cmake --build . --config Release
```

**Opção B:** Usar sem C++ (apenas Python)
```bash
# Quando 2_INICIAR.bat perguntar,
# escolha "S" para continuar sem C++
```

### Erro: "Arquivo .env não encontrado"

```bash
# Execute o configurador:
configurar_ips.bat
```

### Sistema não inicia

```bash
# Reinstale do zero:
1_INSTALACAO_COMPLETA.bat
```

---

## 📊 Comparação dos Scripts

| Característica | 1_INSTALACAO_COMPLETA | 2_INICIAR |
|----------------|-----------------------|-----------|
| **Frequência** | Uma vez / Reinstalação | Diário |
| **Tempo** | 5-10 minutos | 5-10 segundos |
| **Interativo** | Sim (pede IPs) | Não |
| **Compila C++** | Tenta | Não |
| **Instala Python** | Sim | Não |
| **Inicia Sistema** | Não | Sim |

---

## 💡 Dicas

1. **Atalho no Desktop:**
   - Crie atalho de `2_INICIAR.bat` na área de trabalho
   - Clique duplo para iniciar rapidamente

2. **Startup Automático:**
   - Windows + R → `shell:startup`
   - Copie atalho de `2_INICIAR.bat` para lá
   - Sistema inicia automaticamente com Windows

3. **Backup de Configuração:**
   - Mantenha cópia do `.env` funcionando
   - Facilita recuperação rápida

4. **Logs:**
   - Janela do C++ Adapter mostra logs
   - Janela do Python mostra logs da web

---

## 📝 Resumo Rápido

```
PRIMEIRA VEZ:
  1_INSTALACAO_COMPLETA.bat → Instala tudo

USO DIÁRIO:
  2_INICIAR.bat → Roda o sistema

CONFIGURAR IPs:
  configurar_ips.bat → Muda IPs
```

**Simples assim! 🚀**
