import discord
from discord.ext import commands
class VoicemasterCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='voicemaster_setup')
    async def voicemaster_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_setup', description='Executed **.voicemaster_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_reset')
    async def voicemaster_reset(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_reset', description='Executed **.voicemaster_reset** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_name')
    async def voicemaster_name(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_name', description='Executed **.voicemaster_name** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_limit')
    async def voicemaster_limit(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_limit', description='Executed **.voicemaster_limit** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_bitrate')
    async def voicemaster_bitrate(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_bitrate', description='Executed **.voicemaster_bitrate** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_region')
    async def voicemaster_region(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_region', description='Executed **.voicemaster_region** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_lock')
    async def voicemaster_lock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_lock', description='Executed **.voicemaster_lock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_unlock')
    async def voicemaster_unlock(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_unlock', description='Executed **.voicemaster_unlock** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_hide')
    async def voicemaster_hide(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_hide', description='Executed **.voicemaster_hide** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_unhide')
    async def voicemaster_unhide(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_unhide', description='Executed **.voicemaster_unhide** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_permit')
    async def voicemaster_permit(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_permit', description='Executed **.voicemaster_permit** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_reject')
    async def voicemaster_reject(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_reject', description='Executed **.voicemaster_reject** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_claim')
    async def voicemaster_claim(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_claim', description='Executed **.voicemaster_claim** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_transfer')
    async def voicemaster_transfer(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_transfer', description='Executed **.voicemaster_transfer** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_join_role')
    async def voicemaster_join_role(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_join_role', description='Executed **.voicemaster_join_role** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_owner')
    async def voicemaster_owner(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_owner', description='Executed **.voicemaster_owner** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_kick')
    async def voicemaster_kick(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_kick', description='Executed **.voicemaster_kick** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_mute')
    async def voicemaster_mute(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_mute', description='Executed **.voicemaster_mute** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_info')
    async def voicemaster_info(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_info', description='Executed **.voicemaster_info** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='voicemaster_stats')
    async def voicemaster_stats(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .voicemaster_stats', description='Executed **.voicemaster_stats** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(VoicemasterCog(bot))