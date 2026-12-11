import os, discord, asyncio, sqlite3
from discord.ext import commands
from dotenv import load_dotenv
load_dotenv()
# SQLite DB - XP / coins / warns persist even after restart
db = sqlite3.connect("vortex.db")
db.execute("CREATE TABLE IF NOT EXISTS levels (user_id TEXT PRIMARY KEY, xp INTEGER, level INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS economy (user_id TEXT PRIMARY KEY, coins INTEGER)")
db.execute("CREATE TABLE IF NOT EXISTS warns (user_id TEXT, reason TEXT)")
db.commit()
bot = commands.Bot(command_prefix=".", intents=discord.Intents.all(), help_command=None, case_insensitive=True)
bot.db = db
bot.vortex_color = 0xA020F0
@bot.event
async def on_ready():
    print(f"VORTEX ULTIMATE ONLINE as {bot.user} | Prefix . | Guilds {len(bot.guilds)}")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=".help | .play | .rank | VORTEX"))
@bot.event
async def on_message(msg):
    if msg.author.bot or not msg.guild: return
    uid=str(msg.author.id)
    cur=bot.db.execute("SELECT xp, level FROM levels WHERE user_id=?", (uid,)).fetchone()
    xp, lvl = (cur[0]+5, cur[1]) if cur else (5,0)
    new_lvl = xp//100
    if new_lvl>lvl:
        await msg.channel.send(f"🎉 {msg.author.mention} leveled up to **Level {new_lvl}**! Type `.rank` to see your card!")
    bot.db.execute("INSERT OR REPLACE INTO levels VALUES (?,?,?)", (uid, xp, new_lvl)); bot.db.commit()
    await bot.process_commands(msg)
@bot.command(name="help")
async def help_cmd(ctx):
    e=discord.Embed(title="VORTEX ULTIMATE • 1100+ Commands • Prefix .", description="**NEW:**\n🎵 `.play <song>` - REAL music via yt-dlp\n⭐ `.rank` - REAL rank card image\n👋 Welcome card on join\n💰 `.balance .daily .work` - Saved in DB, never resets\n🎟️ `.ticket` - Button ticket system\n\n**ALL:** .help_all for full list\n**Categories:** moderation, levels, tickets, giveaways, voicemaster, starboard, fun, economy, music, config, info, social, security, roles, lastfm, games, ai, welcome, polls, owner", color=0xA020F0)
    await ctx.send(embed=e)
async def main():
    for f in sorted(os.listdir("cogs")):
        if f.endswith(".py") and f!="__init__.py":
            try: await bot.load_extension(f"cogs.{f[:-3]}"); print(f"Loaded {f}")
            except Exception as e: print(f"Failed {f}: {e}")
    await bot.start(os.getenv("DISCORD_TOKEN"))
asyncio.run(main())
