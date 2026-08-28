import discord
from discord.ext import commands
import random

# =========================
# BOT SETUP
# =========================

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

# =========================
# BOT READY
# =========================

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    print("🎉 Fun bot is online!")

# =========================
# HELP
# =========================

@bot.command()
async def help(ctx):
    embed = discord.Embed(
        title="🎉 Fun Bot Commands",
        description="Here are the fun commands you can use!",
    )

    embed.add_field(name="🎱 !8ball <question>", value="Ask the magic 8-ball.", inline=False)
    embed.add_field(name="🎲 !roll", value="Roll a dice.", inline=False)
    embed.add_field(name="🪙 !coinflip", value="Flip a coin.", inline=False)
    embed.add_field(name="😂 !joke", value="Get a random joke.", inline=False)
    embed.add_field(name="⭐ !rate <thing>", value="Rate something from 0-100.", inline=False)
    embed.add_field(name="🎯 !choose <a> <b> ...", value="Choose something randomly.", inline=False)
    embed.add_field(name="💘 !ship @user @user", value="Calculate a random ship percentage.", inline=False)
    embed.add_field(name="👤 !avatar", value="Show your avatar.", inline=False)

    await ctx.send(embed=embed)

# =========================
# 8 BALL
# =========================

@bot.command(name="8ball")
async def eight_ball(ctx, *, question=None):

    if not question:
        await ctx.send("🎱 Ask me a question!")
        return

    answers = [
        "Yes! ✅",
        "No. ❌",
        "Definitely! 🔥",
        "Maybe... 🤔",
        "Absolutely not! 😭",
        "It is very likely. 👀",
        "I don't know... 🤷",
        "Ask me again later. 🔮"
    ]

    await ctx.send(
        f"🎱 **Question:** {question}\n"
        f"**Answer:** {random.choice(answers)}"
    )

# =========================
# ROLL
# =========================

@bot.command()
async def roll(ctx):
    number = random.randint(1, 6)
    await ctx.send(f"🎲 You rolled **{number}**!")

# =========================
# COIN FLIP
# =========================

@bot.command()
async def coinflip(ctx):
    result = random.choice(["Heads 🪙", "Tails 🪙"])
    await ctx.send(f"🪙 **{result}!**")

# =========================
# DICE
# =========================

@bot.command()
async def dice(ctx, sides: int = 6):

    if sides < 2:
        await ctx.send("❌ The dice needs at least 2 sides!")
        return

    if sides > 1000:
        await ctx.send("❌ Maximum is 1000 sides!")
        return

    result = random.randint(1, sides)

    await ctx.send(
        f"🎲 You rolled a **{sides}-sided dice**!\n"
        f"Result: **{result}**"
    )

# =========================
# JOKE
# =========================

@bot.command()
async def joke(ctx):

    jokes = [
        "Why did the computer go to the doctor? Because it had a virus! 💻😂",
        "Why was the math book sad? It had too many problems. 📚😂",
        "What do you call a fake noodle? An impasta! 🍝😂",
        "Why did the gamer bring a ladder? To reach the next level! 🎮😂",
        "What do you call a sleeping bull? A bulldozer! 🐂😂"
    ]

    await ctx.send(random.choice(jokes))

# =========================
# RATE
# =========================

@bot.command()
async def rate(ctx, *, thing=None):

    if not thing:
        await ctx.send("⭐ Tell me what you want me to rate!")
        return

    rating = random.randint(0, 100)

    await ctx.send(
        f"⭐ I rate **{thing}** a **{rating}/100**!"
    )

# =========================
# CHOOSE
# =========================

@bot.command()
async def choose(ctx, *choices):

    if len(choices) < 2:
        await ctx.send("❌ Give me at least two choices!")
        return

    choice = random.choice(choices)

    await ctx.send(
        f"🎯 I choose... **{choice}**!"
    )

# =========================
# SHIP
# =========================

@bot.command()
async def ship(ctx, user1: discord.Member = None, user2: discord.Member = None):

    if not user1 or not user2:
        await ctx.send("💘 Mention two people!\nExample: `!ship @user @user`")
        return

    percentage = random.randint(0, 100)

    if percentage >= 80:
        message = "🔥 Perfect match!"
    elif percentage >= 60:
        message = "💖 Pretty good match!"
    elif percentage >= 40:
        message = "👀 Maybe..."
    else:
        message = "💀 Probably not..."

    await ctx.send(
        f"💘 **Ship Calculator**\n\n"
        f"{user1.mention} ❤️ {user2.mention}\n"
        f"Compatibility: **{percentage}%**\n"
        f"{message}"
    )

# =========================
# AVATAR
# =========================

@bot.command()
async def avatar(ctx, member: discord.Member = None):

    member = member or ctx.author

    embed = discord.Embed(
        title=f"👤 {member.display_name}'s Avatar"
    )

    embed.set_image(url=member.display_avatar.url)

    await ctx.send(embed=embed)

# =========================
# ERROR HANDLER
# =========================

@bot.event
async def on_command_error(ctx, error):

    if isinstance(error, commands.CommandNotFound):
        return

    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ You're missing something in the command.")

    elif isinstance(error, commands.BadArgument):
        await ctx.send("❌ I couldn't understand that.")

    else:
        print(f"Error: {error}")

# =========================
# START BOT
# =========================

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"

bot.run("MTU0MjE1NzQzNDE5NjQ1OTU2MA.GNEoj3.UBLfshv7cSZOIKPeXMhZeWANb18qjoteG7wZ-A")