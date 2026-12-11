import discord
from discord.ext import commands
class GiveawaysCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='giveaway_start')
    async def giveaway_start(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_start', description='Executed **.giveaway_start** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_end')
    async def giveaway_end(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_end', description='Executed **.giveaway_end** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_reroll')
    async def giveaway_reroll(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_reroll', description='Executed **.giveaway_reroll** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_cancel')
    async def giveaway_cancel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_cancel', description='Executed **.giveaway_cancel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_list')
    async def giveaway_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_list', description='Executed **.giveaway_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_edit')
    async def giveaway_edit(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_edit', description='Executed **.giveaway_edit** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_requirements')
    async def giveaway_requirements(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_requirements', description='Executed **.giveaway_requirements** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_blacklist')
    async def giveaway_blacklist(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_blacklist', description='Executed **.giveaway_blacklist** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_entries')
    async def giveaway_entries(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_entries', description='Executed **.giveaway_entries** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_pause')
    async def giveaway_pause(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_pause', description='Executed **.giveaway_pause** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_resume')
    async def giveaway_resume(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_resume', description='Executed **.giveaway_resume** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_template')
    async def giveaway_template(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_template', description='Executed **.giveaway_template** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_winner_role')
    async def giveaway_winner_role(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_winner_role', description='Executed **.giveaway_winner_role** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_history')
    async def giveaway_history(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_history', description='Executed **.giveaway_history** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_stats')
    async def giveaway_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_stats', description='Executed **.giveaway_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_drop')
    async def giveaway_drop(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_drop', description='Executed **.giveaway_drop** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_bonus_entries')
    async def giveaway_bonus_entries(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_bonus_entries', description='Executed **.giveaway_bonus_entries** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_channel')
    async def giveaway_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_channel', description='Executed **.giveaway_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_embed')
    async def giveaway_embed(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_embed', description='Executed **.giveaway_embed** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='giveaway_color')
    async def giveaway_color(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .giveaway_color', description='Executed **.giveaway_color** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(GiveawaysCog(bot))