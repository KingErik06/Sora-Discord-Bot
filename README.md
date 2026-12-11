# ☁️ Sora Discord Bot
## Your community's little sky spirit.

Sora é um bot para Discord desenvolvido em Python,
com foco em funcionalidades de gerenciamento e
interação para comunidades.

## ✨ Funcionalidades

- Sistema de boas-vindas para novos membros.
- Mensagens de despedida quando membros saem.
- Configuração individual por servidor.
- Comandos administrativos para gerenciar
  as configurações de boas-vindas.
- Persistência de dados utilizando SQLite.

## 🛠️ Tecnologias

- Python
- discord.py
- SQLite
- python-dotenv

## 📂 Comandos disponíveis

| Comando | Descrição | Permissão |
| --- | --- | --- |
| `/ping` | Verifica a latência | Todos |
| `/set_welcome` | Define o canal de boas-vindas | Administrador |
| `/get_welcome` | Consulta o canal configurado | Administrador |
| `/delete_welcome` | Remove a configuração | Administrador |