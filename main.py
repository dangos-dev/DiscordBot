# main.py
# This is a simplified Discord bot for easy deployment.

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Set up intents (permissions) for the bot
intents = discord.Intents.default()
intents.message_content = True

# Create a bot instance with a command prefix
bot = commands.Bot(command_prefix='!', intents=intents)

# --- Bot Events ---
@bot.event
async def on_ready():
    """Event that runs when the bot is connected and ready."""
    print(f'{bot.user.name} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} servers')

# --- Bot Commands ---
@bot.command(name='start')
async def start(ctx):
    """Handles the !start command by sending a welcome message."""
    embed = discord.Embed(
        title="Hello! 🍡",
        description="Use the `!echo` command to have me repeat your message, or `!developer` to learn about my creator.",
        color=discord.Color.blue()
    )
    await ctx.send(embed=embed)

@bot.command(name='echo')
async def echo(ctx, *, message: str):
    """Echoes the user's message."""
    embed = discord.Embed(
        description=message,
        color=discord.Color.green()
    )
    embed.set_author(name=f"{ctx.author.display_name} said:")
    await ctx.send(embed=embed)

@bot.command(name='developer')
async def developer(ctx):
    """Provides information about the developer."""
    embed = discord.Embed(
        title="About the Developer",
        description="This bot was created by **Dango**.",
        color=discord.Color.purple()
    )
    embed.add_field(name="Website", value="[dangos.dev](https://dangos.dev)", inline=False)
    await ctx.send(embed=embed)


# Run the bot
if __name__ == "__main__":
    if not DISCORD_TOKEN:
        print("Error: Discord token not found. Make sure you have a .env file with DISCORD_TOKEN=your_token")
    else:
        bot.run(DISCORD_TOKEN)

