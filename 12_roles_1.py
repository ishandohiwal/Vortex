import discord
from discord.ext import commands
class RolesCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='autorole_add')
    async def autorole_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .autorole_add', description='Executed **.autorole_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='autorole_remove')
    async def autorole_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .autorole_remove', description='Executed **.autorole_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='autorole_list')
    async def autorole_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .autorole_list', description='Executed **.autorole_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reactionrole_add')
    async def reactionrole_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reactionrole_add', description='Executed **.reactionrole_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reactionrole_remove')
    async def reactionrole_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reactionrole_remove', description='Executed **.reactionrole_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reactionrole_list')
    async def reactionrole_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reactionrole_list', description='Executed **.reactionrole_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='buttonrole_add')
    async def buttonrole_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .buttonrole_add', description='Executed **.buttonrole_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='buttonrole_remove')
    async def buttonrole_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .buttonrole_remove', description='Executed **.buttonrole_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='buttonrole_list')
    async def buttonrole_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .buttonrole_list', description='Executed **.buttonrole_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='stickyrole_add')
    async def stickyrole_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .stickyrole_add', description='Executed **.stickyrole_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='stickyrole_remove')
    async def stickyrole_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .stickyrole_remove', description='Executed **.stickyrole_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='stickyrole_list')
    async def stickyrole_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .stickyrole_list', description='Executed **.stickyrole_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_menu_create')
    async def role_menu_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_menu_create', description='Executed **.role_menu_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_menu_add')
    async def role_menu_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_menu_add', description='Executed **.role_menu_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_temp')
    async def role_temp(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_temp', description='Executed **.role_temp** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_temp_add')
    async def role_temp_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_temp_add', description='Executed **.role_temp_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_clone')
    async def role_clone(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_clone', description='Executed **.role_clone** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_hoist')
    async def role_hoist(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_hoist', description='Executed **.role_hoist** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_color_set')
    async def role_color_set(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_color_set', description='Executed **.role_color_set** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_gradient')
    async def role_gradient(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_gradient', description='Executed **.role_gradient** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_cleanup')
    async def role_cleanup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_cleanup', description='Executed **.role_cleanup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_stats')
    async def role_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_stats', description='Executed **.role_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='selfrole')
    async def selfrole(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .selfrole', description='Executed **.selfrole** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='selfrole_add')
    async def selfrole_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .selfrole_add', description='Executed **.selfrole_add** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(RolesCog(bot))