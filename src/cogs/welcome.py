import discord
import sqlite3
import database as db
from discord import app_commands
from discord.ext import commands

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        server_id = member.guild.id
        try:
            channel = await self.get_welcome_channel(server_id)
            if channel is None:
                return

        except discord.NotFound as error:
            print(error)
            return

        except discord.Forbidden as error:
            print(error)
            return

        except discord.HTTPException as error:
            print(error)
            return

        except sqlite3.Error as error:
            print(error)
            return

        print(f"Membro Novo! {member.name}.")
        
        embed = discord.Embed(title="Welcome to the Sky!", description=f"Seja bem-vindo ao servidor, {member.name}", color=discord.Color(0xBBF3F9))
        avatar = member.display_avatar
        url = avatar.url
        embed.set_thumbnail(url=url)
        embed.set_footer(text="Sora • Your community's little sky spirit.")
        try:
            await channel.send(embed=embed)

        except discord.Forbidden as error:
            print(error)

        except discord.HTTPException as error:
            print(error)


    @app_commands.command()
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def set_welcome(self, interaction: discord.Interaction, channel: discord.TextChannel):
        try:
            db.set_welcome_channel(interaction.guild_id, channel.id)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message(f"Erro! Canal de Boas-Vindas não registrado. ._.", ephemeral=True)

        else:
            await interaction.response.send_message("Seu canal de Boas-Vindas foi registrado! UwU")


    async def cog_app_command_error(self, interaction, error):
        message = None
        if isinstance(error, app_commands.MissingPermissions):
            message = "Você não tem permissão para utilizar esse comando!"

        elif isinstance(error, app_commands.CommandInvokeError):
            print(error.original)
            message = "Erro ao executar comando!"

        if message is not None:
            if interaction.response.is_done():
                await interaction.followup.send(message, ephemeral=True)
                        
            else:
                await interaction.response.send_message(message, ephemeral=True)

    
    @app_commands.command()
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def get_welcome(self, interaction: discord.Interaction):
        try:
            channel_id = db.get_welcome_channel(interaction.guild_id)
            if channel_id is not None:
                await interaction.response.send_message(f"Canal de Boas-Vindas: <#{channel_id}>.", ephemeral=True)
            else:
                await interaction.response.send_message(f"Não existe um canal de Boas-Vindas registrado.", ephemeral=True)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message(f"Erro na consulta.", ephemeral=True)
            return        


    @app_commands.command()
    @app_commands.guild_only()
    @app_commands.checks.has_permissions(administrator=True)
    async def delete_welcome(self, interaction: discord.Interaction):
        deleted = None
        try:
            deleted = db.delete_welcome_channel(interaction.guild_id)

        except sqlite3.Error as error:
            print(error)
            await interaction.response.send_message(
                "Erro ao desativar as boas-vindas.",
                ephemeral=True)
            return

        else:
            if deleted:
                await interaction.response.send_message(
                    "Boas-vindas desativadas!",
                    ephemeral=True)
            else:
                await interaction.response.send_message(
                    "Não existe uma configuração de boas-vindas neste servidor.",
                    ephemeral=True)


    @commands.Cog.listener()
    async def on_member_remove(self, member):
        server_id = member.guild.id

        try:
            channel = await self.get_welcome_channel(server_id)
            if channel is None:
                return

        except discord.NotFound as error:
            print(error)
            return

        except discord.Forbidden as error:
            print(error)
            return

        except discord.HTTPException as error:
            print(error)
            return

        except sqlite3.Error as error:
            print(error)
            return

        print("Membro saindo... ;-;")

        embed = discord.Embed(title="Até mais, membro!", description=f"Esperamos ver você novamente por aqui, {member.name}. 💙", color=discord.Color(0xBBF3F9))
        avatar = member.display_avatar
        url = avatar.url
        embed.set_thumbnail(url=url)
        embed.set_footer(text="Sora • Your community's little sky spirit.")
        try:
            await channel.send(embed=embed)

        except discord.Forbidden as error:
            print(error)

        except discord.HTTPException as error:
            print(error)


    async def get_welcome_channel(self, server_id):
        channel_id = db.get_welcome_channel(server_id)

        if channel_id is None:
            return None

        channel = self.bot.get_channel(channel_id)

        if channel is None:
            channel = await self.bot.fetch_channel(channel_id)

        return channel


async def setup(bot):
    await bot.add_cog(Welcome(bot))