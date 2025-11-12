import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


bot = commands.Bot(command_prefix="!",  intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado com sucesso como: {bot.user}')

@bot.command(name='hello')
async def hello(ctx):
    await ctx.send('😊Olá! Bem vindo(a) a comunidade iHQnft😁. \n✌️Eu sou o bot oficial da comunidade🤖. \n♾️Sempre estarei aqui para te tirar as principais dúvidas❤️‍🩹. \n😎Preparado(a) para irmos rumo a Blockchain?⛓️')

bot.run(TOKEN)