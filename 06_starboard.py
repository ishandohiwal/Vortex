import discord
from discord.ext import commands
class StarboardCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='starboard_setup')
    async def starboard_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_setup', description='Executed **.starboard_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_channel')
    async def starboard_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_channel', description='Executed **.starboard_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_threshold')
    async def starboard_threshold(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_threshold', description='Executed **.starboard_threshold** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_emoji')
    async def starboard_emoji(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_emoji', description='Executed **.starboard_emoji** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_color')
    async def starboard_color(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_color', description='Executed **.starboard_color** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_selfstar')
    async def starboard_selfstar(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_selfstar', description='Executed **.starboard_selfstar** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_ignore_add')
    async def starboard_ignore_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_ignore_add', description='Executed **.starboard_ignore_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_ignore_list')
    async def starboard_ignore_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_ignore_list', description='Executed **.starboard_ignore_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_lock')
    async def starboard_lock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_lock', description='Executed **.starboard_lock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_unlock')
    async def starboard_unlock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_unlock', description='Executed **.starboard_unlock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_config')
    async def starboard_config(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_config', description='Executed **.starboard_config** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clownboard_setup')
    async def clownboard_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clownboard_setup', description='Executed **.clownboard_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clownboard_channel')
    async def clownboard_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clownboard_channel', description='Executed **.clownboard_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clownboard_threshold')
    async def clownboard_threshold(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clownboard_threshold', description='Executed **.clownboard_threshold** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clownboard_emoji')
    async def clownboard_emoji(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clownboard_emoji', description='Executed **.clownboard_emoji** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clownboard_color')
    async def clownboard_color(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clownboard_color', description='Executed **.clownboard_color** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_top')
    async def starboard_top(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_top', description='Executed **.starboard_top** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='starboard_stats')
    async def starboard_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .starboard_stats', description='Executed **.starboard_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(StarboardCog(bot))