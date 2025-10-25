# bot.py
import os
from dotenv import load_dotenv
import discord
from discord import app_commands
from discord.ext import commands

# === LOAD TOKEN FROM .env FILE ===
# Use ".env" or ".env.txt" depending on your file
load_dotenv(".env")  # or load_dotenv(".env.txt")
TOKEN = os.getenv("TOKEN")

# === CUSTOM HELP MESSAGE ===
HELP_MESSAGE = """
**Help Menu**
- /help -> Shows this help message
- You may need to go fullscreen
- If the macro says outdated you may need to download the latest version
- To get the linkvertise key for the macro click get key and watch a advert to unlock
"""

# === SETUP BOT ===
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# === SYNC SLASH COMMANDS ON READY ===
@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Bot is online as {bot.user}!")

# === /help COMMAND ===
@bot.tree.command(name="help", description="Show help info")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(HELP_MESSAGE, ephemeral=False)

# === RUN BOT ===
if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("ERROR: TOKEN not found. Put TOKEN=your_token in .env")
    bot.run(TOKEN)
