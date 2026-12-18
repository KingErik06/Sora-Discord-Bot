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

## 🛠️; Tecnologias

- Python
- discord.py
- SQLite
- python-dotenv

## ⚙️; Gerenciamento de cargos

- Cadastro de cargos automáticos por servidor.
- Remoção de cargos automáticos.
- Listagem dos cargos configurados.
- Atribuição automática de cargos aos novos membros.
- Cadastro de cargos selecionáveis pelos membros.
- Gerenciamento de Self Roles.

## 📂; Comandos disponíveis

| Comando | Descrição | Permissão |
| --- | --- | --- |
| `/ping` | Verifica a latência | Todos |
| `/set_welcome` | Define o canal de boas-vindas | Administrador |
| `/get_welcome` | Consulta o canal configurado | Administrador |
| `/delete_welcome` | Remove a configuração | Administrador |
| `/add_autorole` | Configura um cargo automático. | Administrador |
| `/remove_autorole` | Remove um cargo automático. | Administrador |
| `/list_autorole` | Lista os cargos automáticos. | Administrador |
| `/add_role` | Cadastra um cargo selecionável. | Administrador |
| `/remove_role` | Remove um cargo selecionável. | Administrador |
| `/list_roles` | Lista os cargos selecionáveis. | Administrador |