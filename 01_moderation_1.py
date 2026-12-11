import discord
from discord.ext import commands
class ModerationCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='ban')
    async def ban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ban', description='Executed **.ban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='unban')
    async def unban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .unban', description='Executed **.unban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='softban')
    async def softban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .softban', description='Executed **.softban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='tempban')
    async def tempban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .tempban', description='Executed **.tempban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='kick')
    async def kick(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .kick', description='Executed **.kick** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='timeout')
    async def timeout(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .timeout', description='Executed **.timeout** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='untimeout')
    async def untimeout(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .untimeout', description='Executed **.untimeout** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='warn')
    async def warn(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .warn', description='Executed **.warn** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='warnings')
    async def warnings(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .warnings', description='Executed **.warnings** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='clearwarnings')
    async def clearwarnings(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .clearwarnings', description='Executed **.clearwarnings** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='purge')
    async def purge(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .purge', description='Executed **.purge** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='purge_user')
    async def purge_user(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .purge_user', description='Executed **.purge_user** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='purge_bots')
    async def purge_bots(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .purge_bots', description='Executed **.purge_bots** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='jail')
    async def jail(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .jail', description='Executed **.jail** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='unjail')
    async def unjail(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .unjail', description='Executed **.unjail** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='mute')
    async def mute(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .mute', description='Executed **.mute** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='unmute')
    async def unmute(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .unmute', description='Executed **.unmute** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='lock')
    async def lock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .lock', description='Executed **.lock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='unlock')
    async def unlock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .unlock', description='Executed **.unlock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='hide')
    async def hide(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .hide', description='Executed **.hide** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='unhide')
    async def unhide(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .unhide', description='Executed **.unhide** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='slowmode')
    async def slowmode(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .slowmode', description='Executed **.slowmode** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='nickname')
    async def nickname(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .nickname', description='Executed **.nickname** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_add')
    async def role_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_add', description='Executed **.role_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_remove')
    async def role_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_remove', description='Executed **.role_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_create')
    async def role_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_create', description='Executed **.role_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='role_delete')
    async def role_delete(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .role_delete', description='Executed **.role_delete** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='nuke')
    async def nuke(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .nuke', description='Executed **.nuke** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemute')
    async def voicemute(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemute', description='Executed **.voicemute** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicedeafen')
    async def voicedeafen(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicedeafen', description='Executed **.voicedeafen** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicekick')
    async def voicekick(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicekick', description='Executed **.voicekick** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='massban')
    async def massban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .massban', description='Executed **.massban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='history')
    async def history(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .history', description='Executed **.history** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='modlog')
    async def modlog(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .modlog', description='Executed **.modlog** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='case')
    async def case(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .case', description='Executed **.case** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(ModerationCog(bot))