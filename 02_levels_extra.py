import discord
from discord.ext import commands
class LevelsExtraCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='levels_enable')
    async def levels_enable(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_enable', description='Executed **.levels_enable** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_disable')
    async def levels_disable(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_disable', description='Executed **.levels_disable** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_message')
    async def levels_message(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_message', description='Executed **.levels_message** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_channel')
    async def levels_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_channel', description='Executed **.levels_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_role_add')
    async def levels_role_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_role_add', description='Executed **.levels_role_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_role_remove')
    async def levels_role_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_role_remove', description='Executed **.levels_role_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_role_list')
    async def levels_role_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_role_list', description='Executed **.levels_role_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_xp_add')
    async def levels_xp_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_xp_add', description='Executed **.levels_xp_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_xp_remove')
    async def levels_xp_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_xp_remove', description='Executed **.levels_xp_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_xp_set')
    async def levels_xp_set(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_xp_set', description='Executed **.levels_xp_set** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_setxp')
    async def levels_setxp(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_setxp', description='Executed **.levels_setxp** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_setrate')
    async def levels_setrate(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_setrate', description='Executed **.levels_setrate** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_ignore_add')
    async def levels_ignore_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_ignore_add', description='Executed **.levels_ignore_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_ignore_list')
    async def levels_ignore_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_ignore_list', description='Executed **.levels_ignore_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_sync')
    async def levels_sync(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_sync', description='Executed **.levels_sync** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_stack')
    async def levels_stack(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_stack', description='Executed **.levels_stack** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_top_text')
    async def levels_top_text(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_top_text', description='Executed **.levels_top_text** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_top_voice')
    async def levels_top_voice(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_top_voice', description='Executed **.levels_top_voice** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_weekly')
    async def levels_weekly(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_weekly', description='Executed **.levels_weekly** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_rewards')
    async def levels_rewards(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_rewards', description='Executed **.levels_rewards** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_card')
    async def levels_card(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_card', description='Executed **.levels_card** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_background')
    async def levels_background(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_background', description='Executed **.levels_background** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_multiplier')
    async def levels_multiplier(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_multiplier', description='Executed **.levels_multiplier** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_announce')
    async def levels_announce(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_announce', description='Executed **.levels_announce** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_prestige')
    async def levels_prestige(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_prestige', description='Executed **.levels_prestige** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='levels_badge')
    async def levels_badge(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .levels_badge', description='Executed **.levels_badge** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(LevelsExtraCog(bot))