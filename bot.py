import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.reactions = True

bot = commands.Bot(command_prefix="!", intents=intents) 
CHANNEL_ID = 1082457277929365575 

@bot.event
async def on_ready():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")
    await bot.tree.sync()
    print(f"Bot conectado como {bot.user}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("¡Bot iniciado y listo para usar!")

bot.run(TOKEN)
