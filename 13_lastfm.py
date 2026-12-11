import discord
from discord.ext import commands
class LastfmCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='lastfm_login')
    async def lastfm_login(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_login', description='Executed **.lastfm_login** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_nowplaying')
    async def lastfm_nowplaying(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_nowplaying', description='Executed **.lastfm_nowplaying** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_recent')
    async def lastfm_recent(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_recent', description='Executed **.lastfm_recent** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_topartists')
    async def lastfm_topartists(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_topartists', description='Executed **.lastfm_topartists** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_topalbums')
    async def lastfm_topalbums(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_topalbums', description='Executed **.lastfm_topalbums** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_toptracks')
    async def lastfm_toptracks(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_toptracks', description='Executed **.lastfm_toptracks** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_whoknows')
    async def lastfm_whoknows(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_whoknows', description='Executed **.lastfm_whoknows** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_collage')
    async def lastfm_collage(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_collage', description='Executed **.lastfm_collage** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_chart')
    async def lastfm_chart(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_chart', description='Executed **.lastfm_chart** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_taste')
    async def lastfm_taste(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_taste', description='Executed **.lastfm_taste** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_pace')
    async def lastfm_pace(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_pace', description='Executed **.lastfm_pace** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_artist')
    async def lastfm_artist(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_artist', description='Executed **.lastfm_artist** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lastfm_compare')
    async def lastfm_compare(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lastfm_compare', description='Executed **.lastfm_compare** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_login')
    async def spotify_login(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_login', description='Executed **.spotify_login** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_play')
    async def spotify_play(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_play', description='Executed **.spotify_play** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_pause')
    async def spotify_pause(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_pause', description='Executed **.spotify_pause** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_next')
    async def spotify_next(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_next', description='Executed **.spotify_next** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_previous')
    async def spotify_previous(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_previous', description='Executed **.spotify_previous** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_like')
    async def spotify_like(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_like', description='Executed **.spotify_like** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_topartists')
    async def spotify_topartists(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_topartists', description='Executed **.spotify_topartists** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_toptracks')
    async def spotify_toptracks(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_toptracks', description='Executed **.spotify_toptracks** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_nowplaying')
    async def spotify_nowplaying(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_nowplaying', description='Executed **.spotify_nowplaying** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_queue')
    async def spotify_queue(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_queue', description='Executed **.spotify_queue** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_search')
    async def spotify_search(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_search', description='Executed **.spotify_search** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='spotify_artist')
    async def spotify_artist(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .spotify_artist', description='Executed **.spotify_artist** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(LastfmCog(bot))