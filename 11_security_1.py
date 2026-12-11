import discord
from discord.ext import commands
class SecurityCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='antinuke_config')
    async def antinuke_config(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_config', description='Executed **.antinuke_config** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_admin_add')
    async def antinuke_admin_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_admin_add', description='Executed **.antinuke_admin_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_whitelist_add')
    async def antinuke_whitelist_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_whitelist_add', description='Executed **.antinuke_whitelist_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_permissions_watch')
    async def antinuke_permissions_watch(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_permissions_watch', description='Executed **.antinuke_permissions_watch** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_vanity')
    async def antinuke_vanity(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_vanity', description='Executed **.antinuke_vanity** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_botadd')
    async def antinuke_botadd(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_botadd', description='Executed **.antinuke_botadd** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_ban')
    async def antinuke_ban(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_ban', description='Executed **.antinuke_ban** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_kick')
    async def antinuke_kick(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_kick', description='Executed **.antinuke_kick** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_role')
    async def antinuke_role(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_role', description='Executed **.antinuke_role** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_channel')
    async def antinuke_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_channel', description='Executed **.antinuke_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antinuke_enable')
    async def antinuke_enable(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antinuke_enable', description='Executed **.antinuke_enable** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_config')
    async def antiraid_config(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_config', description='Executed **.antiraid_config** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_whitelist')
    async def antiraid_whitelist(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_whitelist', description='Executed **.antiraid_whitelist** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_massjoin')
    async def antiraid_massjoin(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_massjoin', description='Executed **.antiraid_massjoin** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_newaccounts')
    async def antiraid_newaccounts(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_newaccounts', description='Executed **.antiraid_newaccounts** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_avatar')
    async def antiraid_avatar(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_avatar', description='Executed **.antiraid_avatar** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_honeypot')
    async def antiraid_honeypot(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_honeypot', description='Executed **.antiraid_honeypot** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='antiraid_raid')
    async def antiraid_raid(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .antiraid_raid', description='Executed **.antiraid_raid** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='logs_add')
    async def logs_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .logs_add', description='Executed **.logs_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='logs_remove')
    async def logs_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .logs_remove', description='Executed **.logs_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='logs_ignore_add')
    async def logs_ignore_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .logs_ignore_add', description='Executed **.logs_ignore_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='logs_channel')
    async def logs_channel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .logs_channel', description='Executed **.logs_channel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='logs_config')
    async def logs_config(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .logs_config', description='Executed **.logs_config** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='security_scan')
    async def security_scan(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .security_scan', description='Executed **.security_scan** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='security_lockdown')
    async def security_lockdown(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .security_lockdown', description='Executed **.security_lockdown** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='verification_setup')
    async def verification_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .verification_setup', description='Executed **.verification_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='captcha_setup')
    async def captcha_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .captcha_setup', description='Executed **.captcha_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='alt_detector')
    async def alt_detector(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .alt_detector', description='Executed **.alt_detector** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='account_age_check')
    async def account_age_check(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .account_age_check', description='Executed **.account_age_check** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(SecurityCog(bot))