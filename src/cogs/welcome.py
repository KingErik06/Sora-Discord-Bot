#Importations:
import discord
from database import get_welcome_channel
from discord.ext import commands

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        server_id = member.guild.id
        channel_id = get_welcome_channel(server_id)
        if channel_id is None:
            return

        print(f"Membro Novo! {member.name}.")
        channel = self.bot.get_channel(channel_id)
        if channel is None:
            return
        
        embed = discord.Embed(title="Welcome to the Sky!", description=f"Seja bem-vindo ao servidor, {member.name}", color=discord.Color(0xBBF3F9))
        avatar = member.display_avatar
        url = avatar.url
        embed.set_thumbnail(url=url)
        embed.set_footer(text="Sora • Your community's little sky spirit.")
        await channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Welcome(bot))