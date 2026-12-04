#Importations:
import discord
from discord.ext import commands

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        print(f"Membro Novo! {member.name}.")
        channel = self.bot.get_channel(1385320629879701514)

        embed = discord.Embed(title="Welcome to the Sky!", description=f"Seja bem-vindo ao servidor, {member.name}", color=discord.Color(0xBBF3F9))
        avatar = member.display_avatar
        url = avatar.url
        embed.set_thumbnail(url=url)
        embed.set_footer(text="Sora • Your community's little sky spirit.")
        await channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Welcome(bot))