import discord, random
from discord.ext import commands
class EconomyDB(commands.Cog):
    def __init__(self,bot): self.bot=bot
    def get(self,uid):
        r=self.bot.db.execute("SELECT coins FROM economy WHERE user_id=?", (uid,)).fetchone(); return r[0] if r else 0
    def set(self,uid,amt): self.bot.db.execute("INSERT OR REPLACE INTO economy VALUES (?,?)", (uid, amt)); self.bot.db.commit()
    @commands.command(name="balance")
    async def bal(self,ctx,member:discord.Member=None):
        m=member or ctx.author; await ctx.send(f"💰 {m.display_name}: **{self.get(str(m.id))}** coins")
    @commands.command(name="daily")
    async def daily(self,ctx):
        amt=random.randint(100,500); uid=str(ctx.author.id); self.set(uid, self.get(uid)+amt); await ctx.send(f"💰 Daily +{amt} coins! Balance: {self.get(uid)}")
    @commands.command(name="work")
    async def work(self,ctx):
        amt=random.randint(50,250); uid=str(ctx.author.id); self.set(uid, self.get(uid)+amt); await ctx.send(f"💼 Worked +{amt} coins!")
    @commands.command(name="beg")
    async def beg(self,ctx):
        amt=random.randint(1,100); uid=str(ctx.author.id); self.set(uid, self.get(uid)+amt); await ctx.send(f"🥺 Got {amt} coins!")
    @commands.command(name="pay")
    async def pay(self,ctx,member:discord.Member=None,amt:int=0):
        if not member: return await ctx.send("Usage: `.pay @user 100`")
        self.set(str(ctx.author.id), self.get(str(ctx.author.id))-amt); self.set(str(member.id), self.get(str(member.id))+amt); await ctx.send(f"Paid {amt} to {member}")
    @commands.command(name="slots")
    async def slots(self,ctx,bet:int=50):
        uid=str(ctx.author.id); win=bet*3 if random.random()>0.6 else 0; self.set(uid, self.get(uid)+win-bet); await ctx.send(f"🎰 {'Won '+str(win) if win else 'Lost '+str(bet)} | Balance: {self.get(uid)}")
    @commands.command(name="rob")
    async def rob(self,ctx,member:discord.Member=None):
        amt=random.randint(10,100); uid=str(ctx.author.id); self.set(uid, self.get(uid)+amt); await ctx.send(f"🦹 Robbed {amt} from {member}")
async def setup(bot): await bot.add_cog(EconomyDB(bot))
