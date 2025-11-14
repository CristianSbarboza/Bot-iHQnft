# cogs/geral.py

import discord
from discord.ext import commands

class Geral(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='ping')
    async def ping(self, ctx):
        latency = round(self.bot.latency * 1000)
        await ctx.send(f'Pong! Latência: {latency}ms')

    @commands.command(name='sobre')
    async def sobre(self, ctx):
        embed = discord.Embed(
            title='Sobre o Bot iHQnft',
            description=f'Sou um bot criado para tirar as principais dúvidas sobre nossa comunidade, tokem ou cursos.',
            color=discord.Color.purple()
        )
        embed.add_field(name='Comandos disponíveis', value="`!ping`, `!sobre`, `!setup_ticket`", inline=False)
        embed.set_footer(text='Criado pela iHQnft')
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Geral(bot))