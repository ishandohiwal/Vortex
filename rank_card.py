import discord, io
from discord.ext import commands
from PIL import Image, ImageDraw, ImageFont
class RankCard(commands.Cog):
    def __init__(self,bot): self.bot=bot
    def make_card(self, username, avatar_bytes, xp, level):
        W,H=900,260
        img=Image.new("RGB",(W,H),(15,10,25))
        d=ImageDraw.Draw(img)
        # vortex gradient bar
        for x in range(W):
            d.line([(x,0),(x,H)], fill=(int(160*x/W), 20, int(240*x/W)))
        # dark card overlay
        d.rounded_rectangle([15,15,W-15,H-15], radius=25, fill=(20,14,35))
        d.ellipse([35,35,195,195], fill=(100,20,200), outline=(180,80,255), width=4)
        d.text((35,200), "VORTEX", fill=(180,120,255))
        # text
        try: font_big=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 42)
        except: font_big=ImageFont.load_default()
        try: font_small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        except: font_small=ImageFont.load_default()
        d.text((230,45), username[:20], font=font_big, fill=(255,255,255))
        d.text((230,105), f"LEVEL {level}  •  {xp} XP", font=font_small, fill=(200,170,255))
        # progress bar
        prog = (xp % 100)/100
        d.rounded_rectangle([230,155,830,185], radius=12, fill=(50,40,80))
        d.rounded_rectangle([230,155,230+int(600*prog),185], radius=12, fill=(168,85,247))
        d.text((230,195), f"{xp%100}/100 XP to next level  •  Prefix .", font=font_small, fill=(150,150,170))
        buf=io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0); return buf
    @commands.command(name="rank")
    async def rank(self,ctx,member:discord.Member=None):
        m=member or ctx.author
        row=self.bot.db.execute("SELECT xp, level FROM levels WHERE user_id=?", (str(m.id),)).fetchone()
        xp, lvl = row if row else (0,0)
        # avatar bytes optional - use placeholder if fails
        buf=self.make_card(m.display_name, None, xp, lvl)
        await ctx.send(f"⭐ **{m.display_name}** - Rank Card", file=discord.File(buf, filename="vortex-rank.png"))
    @commands.command(name="leaderboard")
    async def lb(self,ctx):
        rows=self.bot.db.execute("SELECT user_id, xp, level FROM levels ORDER BY xp DESC LIMIT 10").fetchall()
        txt="\n".join(f"{i+1}. <@{r[0]}> — Lv {r[2]} | {r[1]} XP" for i,r in enumerate(rows)) or "No XP yet. Chat to earn!"
        await ctx.send(embed=discord.Embed(title="🏆 VORTEX Leaderboard", description=txt, color=0xA020F0))
    @commands.command(name="setlevel")
    @commands.has_permissions(administrator=True)
    async def setlevel(self,ctx,member:discord.Member=None,lvl:int=0):
        if member: self.bot.db.execute("INSERT OR REPLACE INTO levels VALUES (?,?,?)", (str(member.id), lvl*100, lvl)); self.bot.db.commit(); await ctx.send(f"Set {member} to Level {lvl}")
async def setup(bot): await bot.add_cog(RankCard(bot))
