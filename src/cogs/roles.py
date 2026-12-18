import discord
import sqlite3
import database as db
from discord import app_commands
from discord.ext import commands
from cogs.views.self_roles import SelfRolesView

class Roles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    def check_bot_permissions_hierarchy(self, guild: discord.Guild, role: discord.Role):
        bot_member = guild.me
        if not bot_member.guild_permissions.manage_roles:
            message = "Eu não tenho a permissão de gerenciar cargos. ._."
            return False, message

        if role >= bot_member.top_role:
            message = "Esse cargo está acima ou no mesmo nível do meu cargo mais alto. ._."
            return False, message
                
        message = "Tudo certo! Permissões verificadas!. ._."
        return True, message


    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        try:
            roles_list = db.get_roles(server_id=member.guild.id, role_type="autorole")

            if not roles_list:
                return
            
            for r in roles_list:
                try: 
                    role_id = r[0]
                    role = member.guild.get_role(role_id)

                    if role is None:
                        continue

                    valid, message = self.check_bot_permissions_hierarchy(guild=member.guild, role=role)

                    if not valid:
                        print(message)
                        continue

                    await member.add_roles(role, reason="autorole")

                except discord.Forbidden as error:
                    print(f"Sem permissão para atribuir {role.name}: {error}.")

                except discord.HTTPException as error:
                    print(f"Erro ao atribuir {role.name}: {error}.")

        except sqlite3.Error as error:
            print(f"Erro ao consultar Autoroles: {error}.")


    @app_commands.command(name="add_autorole", description="Adiciona um cargo automático ao servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def add_autorole(self, interaction: discord.Interaction, role: discord.Role):
        try:
            valid, message = self.check_bot_permissions_hierarchy(guild=interaction.guild, role=role)
            if not valid:
                await interaction.response.send_message(message, ephemeral=True)
                return

            registration = db.add_role(interaction.guild_id, role_id=role.id, role_type="autorole") 
            if registration:
                await interaction.response.send_message("Cargo Automático cadastrado. ^-^", ephemeral=True)
            else:
                await interaction.response.send_message("Erro: Este Cargo Automático já foi cadastrado.", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro: Cargo Automático não foi cadastrado. ;-;", ephemeral=True)


    @app_commands.command(name="remove_autorole", description="Remove um cargo automático do servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def remove_autorole(self, interaction: discord.Interaction, role: discord.Role):
        try:
            valid = db.delete_role(interaction.guild_id, role_id=role.id, role_type="autorole")
            if valid:
                await interaction.response.send_message("Cargo Automático removido. ^-^", ephemeral=True)
            else:
                await interaction.response.send_message("Esse cargo não está configurado como Autorole. ._.", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro: Cargo Automático não foi removido. ;-;", ephemeral=True)


    @app_commands.command(name="list_autorole", description="Lista os cargos automáticos do servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def list_autorole(self, interaction: discord.Interaction):
        try:
            message = ""
            roles_list = db.get_roles(server_id=interaction.guild_id,role_type="autorole")

            if not roles_list:
                await interaction.response.send_message("Não existem Cargos Automáticos cadastrados.",ephemeral=True)
                return

            for r in roles_list:
                role_id = r[0]
                role = interaction.guild.get_role(role_id)

                if role is None:
                    continue

                message += f"{role.mention}\n"

            if not message:
                await interaction.response.send_message("Os cargos cadastrados não foram encontrados no servidor", ephemeral=True)
                return

            await interaction.response.send_message(f"Lista de Cargos Automáticos:\n{message}", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro ao consultar os Cargos Automáticos.", ephemeral=True)


    @app_commands.command(name="add_role", description="Adiciona um cargo selecionável ao servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def add_role(self, interaction: discord.Interaction, role: discord.Role):
        try:
            valid, message = self.check_bot_permissions_hierarchy(guild=interaction.guild, role=role)
            if not valid:
                await interaction.response.send_message(message, ephemeral=True)
                return

            registration = db.add_role(interaction.guild_id, role_id=role.id, role_type="self_role")
            if registration:
                await interaction.response.send_message("Cargo Selecionável cadastrado. ^-^", ephemeral=True)

            else:
                await interaction.response.send_message("Erro: Este Cargo já foi cadastrado.", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro: Cargo Selecionável não cadastrado. ;-;", ephemeral=True)


    @app_commands.command(name="remove_role", description="Remove um cargo selecionável do servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def remove_role(self, interaction: discord.Interaction, role: discord.Role):
        try:
            valid = db.delete_role(interaction.guild_id, role_id=role.id, role_type="self_role")
            if valid:
                await interaction.response.send_message("Cargo selecionável removido! ^-^", ephemeral=True)
            else:
                await interaction.response.send_message("Esse cargo não está cadastrado como Self Role. ._.", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro: Cargo selecionável não removido.", ephemeral=True)


    @app_commands.command(name="list_roles", description="Lista os cargos selecionáveis do servidor.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def list_roles(self, interaction: discord.Interaction):
        try:
            message = ""
            roles_list = db.get_roles(server_id=interaction.guild_id, role_type="self_role")

            if not roles_list:
                await interaction.response.send_message("Não existem Cargos Selecionáveis cadastrados.", ephemeral=True)
                return

            for r in roles_list:
                role_id = r[0]
                role = interaction.guild.get_role(role_id)

                if role is None:
                    continue

                message += f"{role.mention}\n"

            if not message:
                await interaction.response.send_message("Os cargos cadastrados não foram encontrados no servidor.", ephemeral=True)
                return

            await interaction.response.send_message(f"Lista de Cargos Selecionáveis:\n{message}", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message("Erro ao consultar os Cargos Selecionáveis.", ephemeral=True)


    @app_commands.command(name="setup_roles", description="Consulta os cargos selecionáveis.")
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def setup_roles(self, interaction: discord.Interaction):
        try:
            roles_list = db.get_roles(server_id=interaction.guild_id, role_type="self_role")

            if not roles_list:
                await interaction.response.send_message("Lista vazia.", ephemeral=True)
                return

            roles = []
            for r in roles_list:
                role_id = r[0]
                role = interaction.guild.get_role(role_id)

                if role is not None:
                    roles.append(role)

            if not roles:
                await interaction.response.send_message("Lista vazia.", ephemeral=True)
                return

            view = SelfRolesView(roles)
            await interaction.response.send_message("Escolha os cargos que deseja receber ou remover!", view=view)

            message = await interaction.original_response()

            db.set_role_menu(
                server_id=interaction.guild_id, channel_id=message.channel.id, message_id=message.id)

        except sqlite3.Error as error:
            print(error)
            

async def setup(bot):
    await bot.add_cog(Roles(bot))