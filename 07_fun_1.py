import discord
from discord.ext import commands
class FunCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='meme')
    async def meme(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .meme', description='Executed **.meme** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='8ball')
    async def 8ball(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .8ball', description='Executed **.8ball** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='coinflip')
    async def coinflip(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .coinflip', description='Executed **.coinflip** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='dice')
    async def dice(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .dice', description='Executed **.dice** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='rps')
    async def rps(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .rps', description='Executed **.rps** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='roast')
    async def roast(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .roast', description='Executed **.roast** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ship')
    async def ship(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ship', description='Executed **.ship** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='hug')
    async def hug(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .hug', description='Executed **.hug** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='slap')
    async def slap(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .slap', description='Executed **.slap** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='kiss')
    async def kiss(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .kiss', description='Executed **.kiss** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pat')
    async def pat(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pat', description='Executed **.pat** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='kill')
    async def kill(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .kill', description='Executed **.kill** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='joke')
    async def joke(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .joke', description='Executed **.joke** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='quote')
    async def quote(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .quote', description='Executed **.quote** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='dadjoke')
    async def dadjoke(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .dadjoke', description='Executed **.dadjoke** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pickup')
    async def pickup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pickup', description='Executed **.pickup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='compliment')
    async def compliment(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .compliment', description='Executed **.compliment** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fact')
    async def fact(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fact', description='Executed **.fact** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='trivia')
    async def trivia(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .trivia', description='Executed **.trivia** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='wouldyourather')
    async def wouldyourather(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .wouldyourather', description='Executed **.wouldyourather** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='truth')
    async def truth(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .truth', description='Executed **.truth** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='dare')
    async def dare(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .dare', description='Executed **.dare** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='howgay')
    async def howgay(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .howgay', description='Executed **.howgay** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pp')
    async def pp(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pp', description='Executed **.pp** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='iq')
    async def iq(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .iq', description='Executed **.iq** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='aura')
    async def aura(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .aura', description='Executed **.aura** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='rizz')
    async def rizz(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .rizz', description='Executed **.rizz** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='emojify')
    async def emojify(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .emojify', description='Executed **.emojify** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reverse')
    async def reverse(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reverse', description='Executed **.reverse** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='mock')
    async def mock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .mock', description='Executed **.mock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='shout')
    async def shout(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .shout', description='Executed **.shout** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='uwu')
    async def uwu(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .uwu', description='Executed **.uwu** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ascii')
    async def ascii(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ascii', description='Executed **.ascii** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='cat')
    async def cat(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .cat', description='Executed **.cat** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='dog')
    async def dog(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .dog', description='Executed **.dog** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fox')
    async def fox(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fox', description='Executed **.fox** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='anime')
    async def anime(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .anime', description='Executed **.anime** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='waifu')
    async def waifu(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .waifu', description='Executed **.waifu** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='horoscope')
    async def horoscope(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .horoscope', description='Executed **.horoscope** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='choose')
    async def choose(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .choose', description='Executed **.choose** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='random_number')
    async def random_number(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .random_number', description='Executed **.random_number** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(FunCog(bot))