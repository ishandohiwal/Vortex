import discord
from discord.ext import commands
class TicketsExtraCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='ticket_create')
    async def ticket_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_create', description='Executed **.ticket_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_close')
    async def ticket_close(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_close', description='Executed **.ticket_close** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_reopen')
    async def ticket_reopen(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_reopen', description='Executed **.ticket_reopen** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_delete')
    async def ticket_delete(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_delete', description='Executed **.ticket_delete** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_claim')
    async def ticket_claim(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_claim', description='Executed **.ticket_claim** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_add')
    async def ticket_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_add', description='Executed **.ticket_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_remove')
    async def ticket_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_remove', description='Executed **.ticket_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_rename')
    async def ticket_rename(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_rename', description='Executed **.ticket_rename** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_move')
    async def ticket_move(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_move', description='Executed **.ticket_move** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_transcript')
    async def ticket_transcript(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_transcript', description='Executed **.ticket_transcript** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_list')
    async def ticket_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_list', description='Executed **.ticket_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_stats')
    async def ticket_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_stats', description='Executed **.ticket_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_panel')
    async def ticket_panel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_panel', description='Executed **.ticket_panel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_form')
    async def ticket_form(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_form', description='Executed **.ticket_form** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_blacklist_add')
    async def ticket_blacklist_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_blacklist_add', description='Executed **.ticket_blacklist_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_blacklist_list')
    async def ticket_blacklist_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_blacklist_list', description='Executed **.ticket_blacklist_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_priority')
    async def ticket_priority(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_priority', description='Executed **.ticket_priority** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_note')
    async def ticket_note(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_note', description='Executed **.ticket_note** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_archive')
    async def ticket_archive(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_archive', description='Executed **.ticket_archive** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_category')
    async def ticket_category(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_category', description='Executed **.ticket_category** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_limit')
    async def ticket_limit(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_limit', description='Executed **.ticket_limit** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_feedback')
    async def ticket_feedback(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_feedback', description='Executed **.ticket_feedback** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ticket_logs')
    async def ticket_logs(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ticket_logs', description='Executed **.ticket_logs** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(TicketsExtraCog(bot))