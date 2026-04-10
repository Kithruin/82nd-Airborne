import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ==============================
# CONFIG
# ==============================

PROMOTION_CHANNEL_ID = 123456789012345678  # replace
ALLOWED_PROMOTER_ROLE_IDS = {1430151458300366949, 1481030854426890291, 1430544223463145483}  # replace
RANK_ROLE_IDS = {
    1463209867551703093,
    1431279453228499036,
    1431279386396459038,
    1431279297867284521,
    1431279297867284521,
    1431279240258523177,
    1431279200077353001,
    1431279151003996211,
    1431279085639831635,
    1431278167967928461,
}  # replace with ALL rank roles

PING_ALLOWED_ROLE_IDS = {1403555158163587083, 1173817693401526274}  # roles allowed to use !ping

# ==============================

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

# ==============================
# RESTRICTED PING
# ==============================

@bot.command()
async def ping(ctx):
    if not any(role.id in PING_ALLOWED_ROLE_IDS for role in ctx.author.roles):
        return  # silent ignore (no message)

    await ctx.send("Pong!")

# ==============================
# PROMOTION SYSTEM
# ==============================

@bot.command(name="promote")
async def promote(ctx, member: discord.Member, new_rank: discord.Role, *, reason: str):

    # Channel check
    if ctx.channel.id != 1492267647205769266:
        await ctx.send("Use this in the promotions channel.")
        return

    # Permission check
    if not any(role.id in ALLOWED_PROMOTER_ROLE_IDS for role in ctx.author.roles):
        await ctx.send("You are not authorized to promote.")
        return

    # Rank validation
    if new_rank.id not in RANK_ROLE_IDS:
        await ctx.send("Invalid rank role.")
        return

    # Remove old rank(s)
    old_roles = [role for role in member.roles if role.id in RANK_ROLE_IDS and role != new_rank]
    if old_roles:
        await member.remove_roles(*old_roles)

    # Add new rank
    if new_rank not in member.roles:
        await member.add_roles(new_rank)

    # EMBED
    embed = discord.Embed(
        title="🪂 82ND AIRBORNE PROMOTION",
        description=f"{member.mention} has been promoted.",
        color=discord.Color.green()
    )

    embed.add_field(name="New Rank", value=new_rank.mention, inline=True)
    embed.add_field(name="Issued By", value=ctx.author.mention, inline=True)
    embed.add_field(name="Reason", value=reason, inline=False)

    removed = ", ".join(role.mention for role in old_roles) if old_roles else "None"
    embed.add_field(name="Previous Rank Removed", value=removed, inline=False)

    embed.set_footer(text="82nd Airborne Division • All the Way")

    await ctx.send(embed=embed)

# ==============================

bot.run(TOKEN)
