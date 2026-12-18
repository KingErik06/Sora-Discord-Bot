# ☁️ Sora Discord Bot
## Your community's little sky spirit.

Sora é um bot para Discord desenvolvido em Python,
com foco em funcionalidades de gerenciamento e
interação para comunidades.

## ✨; Funcionalidades

- Sistema de boas-vindas para novos membros.
- Mensagens de despedida quando membros saem.
- Configuração individual por servidor.
- Comandos administrativos para gerenciar
  as configurações de boas-vindas.
- Persistência de dados utilizando SQLite.
- Sistemas de cargos automáticos (Autorole) e cargos selecionáveis (Self Roles).

## 🛠️; Tecnologias

- Python
- discord.py
- SQLite
- python-dotenv

## ⚙️; Gerenciamento de cargos

### 🤖; Autorole

Sistema responsável por atribuir automaticamente cargos aos novos membros do servidor.

**Funcionalidades:**
- Cadastro de cargos automáticos.
- Remoção de cargos automáticos.
- Listagem dos cargos configurados.
- Atribuição automática de múltiplos cargos aos novos membros.

### 🎭; Self Roles

Sistema que permite aos membros gerenciar seus próprios cargos por meio de um menu de seleção interativo.

**Funcionalidades:**
- Cadastro de cargos selecionáveis.
- Remoção de cargos cadastrados.
- Listagem dos cargos disponíveis.
- Publicação de um menu interativo de seleção.
- Atribuição de múltiplos cargos de uma só vez.
- Remoção de múltiplos cargos de uma só vez.

## 📂; Comandos disponíveis

| Comando | Descrição | Permissão |
| --- | --- | --- |
| `/ping` | Verifica a latência do bot. | Todos |
| `/set_welcome` | Define o canal de boas-vindas. | Administrador |
| `/get_welcome` | Consulta o canal configurado. | Administrador |
| `/delete_welcome` | Remove a configuração. | Administrador |
| `/add_autorole` | Configura um cargo automático. | Administrador |
| `/remove_autorole` | Remove um cargo automático. | Administrador |
| `/list_autorole` | Lista os cargos automáticos. | Administrador |
| `/add_role` | Cadastra um cargo selecionável. | Administrador |
| `/remove_role` | Remove um cargo selecionável. | Administrador |
| `/list_roles` | Lista os cargos selecionáveis. | Administrador |
| `/setup_roles` | Publica o menu interativo de Self Roles. | Administrador |