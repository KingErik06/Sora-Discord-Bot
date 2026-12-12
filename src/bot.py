import os
import discord
from database import init_db
from discord.ext import commands
from dotenv import load_dotenv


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
        

bot = Sora(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}.")
 

@bot.tree.command()
async def ping(interaction: discord.Interaction):
    latencia = round(bot.latency * 1000)
    await interaction.response.send_message(f"Pong! Latência: {latencia}ms.")


bot.run(TOKEN)
