import discord
from discord.ext import commands
class SocialCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='youtube_search')
    async def youtube_search(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .youtube_search', description='Executed **.youtube_search** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='youtube_channel')
    async def youtube_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .youtube_channel', description='Executed **.youtube_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='youtube_notify_add')
    async def youtube_notify_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .youtube_notify_add', description='Executed **.youtube_notify_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='twitch_user')
    async def twitch_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .twitch_user', description='Executed **.twitch_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='twitch_notify_add')
    async def twitch_notify_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .twitch_notify_add', description='Executed **.twitch_notify_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='kick_user')
    async def kick_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .kick_user', description='Executed **.kick_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='tiktok_user')
    async def tiktok_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .tiktok_user', description='Executed **.tiktok_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='instagram_user')
    async def instagram_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .instagram_user', description='Executed **.instagram_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reddit_post')
    async def reddit_post(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reddit_post', description='Executed **.reddit_post** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reddit_user')
    async def reddit_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reddit_user', description='Executed **.reddit_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='twitter_user')
    async def twitter_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .twitter_user', description='Executed **.twitter_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pinterest_search')
    async def pinterest_search(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pinterest_search', description='Executed **.pinterest_search** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='soundcloud_search')
    async def soundcloud_search(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .soundcloud_search', description='Executed **.soundcloud_search** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='crypto_price')
    async def crypto_price(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .crypto_price', description='Executed **.crypto_price** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='crypto_chart')
    async def crypto_chart(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .crypto_chart', description='Executed **.crypto_chart** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='crypto_convert')
    async def crypto_convert(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .crypto_convert', description='Executed **.crypto_convert** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='crypto_trending')
    async def crypto_trending(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .crypto_trending', description='Executed **.crypto_trending** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fortnite_shop')
    async def fortnite_shop(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fortnite_shop', description='Executed **.fortnite_shop** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fortnite_stats')
    async def fortnite_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fortnite_stats', description='Executed **.fortnite_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fortnite_cosmetic')
    async def fortnite_cosmetic(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fortnite_cosmetic', description='Executed **.fortnite_cosmetic** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='valorant_stats')
    async def valorant_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .valorant_stats', description='Executed **.valorant_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='minecraft_server')
    async def minecraft_server(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .minecraft_server', description='Executed **.minecraft_server** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='roblox_user')
    async def roblox_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .roblox_user', description='Executed **.roblox_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='steam_user')
    async def steam_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .steam_user', description='Executed **.steam_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='osu_user')
    async def osu_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .osu_user', description='Executed **.osu_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='chess_profile')
    async def chess_profile(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .chess_profile', description='Executed **.chess_profile** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(SocialCog(bot))