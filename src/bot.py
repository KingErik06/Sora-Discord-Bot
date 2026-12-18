import os
import discord
import database as db
from database import init_db
from discord.ext import commands
from dotenv import load_dotenv
from cogs.views.self_roles import SelfRolesView


load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN is None:
    raise RuntimeError("DISCORD_TOKEN não encontrado!")


intents = discord.Intents.default()
intents.message_content = True
intents.members = True 

class Sora(commands.Bot):
    async def setup_hook(self):
        init_db()
        await self.load_extension("cogs.welcome")
        await self.load_extension("cogs.roles")
        guild = discord.Object(id=1177415381770588330)
        
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)
    
        self.tree.clear_commands(guild=None)
        await self.tree.sync()

        self.loop.create_task(self.restore_role_views())

    async def restore_role_views(self):
        await self.wait_until_ready()

        for guild in self.guilds:
            menu_data = db.get_role_menu(guild.id)

            if menu_data is None:
                continue

            channel_id, message_id = menu_data
            roles_list = db.get_roles(server_id=guild.id, role_type="self_role")

            if not roles_list:
                continue

            roles = []
            for r in roles_list:
                role = guild.get_role(r[0])

                if role is not None:
                    roles.append(role)

            if not roles:
                continue

            view = SelfRolesView(roles)
            self.add_view(view, message_id=message_id)


bot = Sora(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}.")
 

@bot.tree.command()
async def ping(interaction: discord.Interaction):
    latencia = round(bot.latency * 1000)
    await interaction.response.send_message(f"Pong! Latência: {latencia}ms.")


bot.run(TOKEN)
