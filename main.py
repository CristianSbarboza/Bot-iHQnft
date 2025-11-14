import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

INITIAL_EXTENSIONS = [
    'cogs.geral',
    'cogs.tickets',
    'cogs.registro',
]

@bot.event
async def on_ready():
    print(f'Bot conectado com sucesso como: {bot.user}')
    
    for extension in INITIAL_EXTENSIONS:
        try:
            await bot.load_extension(extension)
        except Exception as e:
            print(f'Falha ao carregar Cog {extension}. Erro: {e}')

bot.run(TOKEN)