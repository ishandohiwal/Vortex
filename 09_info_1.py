import discord
from discord.ext import commands
class InfoCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='userinfo')
    async def userinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .userinfo', description='Executed **.userinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='serverinfo')
    async def serverinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .serverinfo', description='Executed **.serverinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='avatar')
    async def avatar(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .avatar', description='Executed **.avatar** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='banner')
    async def banner(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .banner', description='Executed **.banner** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='roleinfo')
    async def roleinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .roleinfo', description='Executed **.roleinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='channelinfo')
    async def channelinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .channelinfo', description='Executed **.channelinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='emojiinfo')
    async def emojiinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .emojiinfo', description='Executed **.emojiinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='emoji_extract')
    async def emoji_extract(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .emoji_extract', description='Executed **.emoji_extract** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='sticker_extract')
    async def sticker_extract(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .sticker_extract', description='Executed **.sticker_extract** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ping')
    async def ping(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ping', description='Executed **.ping** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='uptime')
    async def uptime(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .uptime', description='Executed **.uptime** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='invite')
    async def invite(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .invite', description='Executed **.invite** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='botinfo')
    async def botinfo(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .botinfo', description='Executed **.botinfo** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='editsnipe')
    async def editsnipe(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .editsnipe', description='Executed **.editsnipe** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reactionsnipe')
    async def reactionsnipe(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reactionsnipe', description='Executed **.reactionsnipe** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clearsnipe')
    async def clearsnipe(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clearsnipe', description='Executed **.clearsnipe** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='remind')
    async def remind(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .remind', description='Executed **.remind** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='timer_add')
    async def timer_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .timer_add', description='Executed **.timer_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='timer_list')
    async def timer_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .timer_list', description='Executed **.timer_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='poll_create')
    async def poll_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .poll_create', description='Executed **.poll_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='suggest')
    async def suggest(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .suggest', description='Executed **.suggest** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='calc')
    async def calc(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .calc', description='Executed **.calc** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='qr')
    async def qr(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .qr', description='Executed **.qr** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='translate')
    async def translate(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .translate', description='Executed **.translate** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='weather')
    async def weather(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .weather', description='Executed **.weather** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='define')
    async def define(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .define', description='Executed **.define** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='wikipedia')
    async def wikipedia(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .wikipedia', description='Executed **.wikipedia** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='membercount')
    async def membercount(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .membercount', description='Executed **.membercount** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='boosters')
    async def boosters(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .boosters', description='Executed **.boosters** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='invites')
    async def invites(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .invites', description='Executed **.invites** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='whois')
    async def whois(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .whois', description='Executed **.whois** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(InfoCog(bot))