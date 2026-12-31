import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is not set in the environment.")

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="v!fm", intents=intents)


@bot.event
async def on_ready() -> None:
    if bot.user:
        print(f"V2B3 FM online as {bot.user} (ID: {bot.user.id})")


@bot.command(name="ping")
async def ping(ctx: commands.Context) -> None:
    await ctx.send(f"Pong! {round(bot.latency * 1000)} ms")
bot.run(TOKEN)
