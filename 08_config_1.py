import discord
from discord.ext import commands
class ConfigCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='config_setup')
    async def config_setup(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_setup', description='Executed **.config_setup** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_welcome_add')
    async def config_welcome_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_welcome_add', description='Executed **.config_welcome_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_welcome_remove')
    async def config_welcome_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_welcome_remove', description='Executed **.config_welcome_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_goodbye_add')
    async def config_goodbye_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_goodbye_add', description='Executed **.config_goodbye_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_boost_add')
    async def config_boost_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_boost_add', description='Executed **.config_boost_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_alias_add')
    async def config_alias_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_alias_add', description='Executed **.config_alias_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_alias_list')
    async def config_alias_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_alias_list', description='Executed **.config_alias_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_webhook_create')
    async def config_webhook_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_webhook_create', description='Executed **.config_webhook_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_webhook_send')
    async def config_webhook_send(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_webhook_send', description='Executed **.config_webhook_send** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_component_create')
    async def config_component_create(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_component_create', description='Executed **.config_component_create** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='config_customize_avatar')
    async def config_customize_avatar(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .config_customize_avatar', description='Executed **.config_customize_avatar** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='settings_staff_set')
    async def settings_staff_set(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .settings_staff_set', description='Executed **.settings_staff_set** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='settings_modlog')
    async def settings_modlog(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .settings_modlog', description='Executed **.settings_modlog** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='settings_dj')
    async def settings_dj(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .settings_dj', description='Executed **.settings_dj** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='settings_autoplay')
    async def settings_autoplay(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .settings_autoplay', description='Executed **.settings_autoplay** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_word_add')
    async def filter_word_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_word_add', description='Executed **.filter_word_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_word_remove')
    async def filter_word_remove(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_word_remove', description='Executed **.filter_word_remove** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_invite_add')
    async def filter_invite_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_invite_add', description='Executed **.filter_invite_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_links_add')
    async def filter_links_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_links_add', description='Executed **.filter_links_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_spam')
    async def filter_spam(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_spam', description='Executed **.filter_spam** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='filter_caps')
    async def filter_caps(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .filter_caps', description='Executed **.filter_caps** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='boosterrole_color')
    async def boosterrole_color(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .boosterrole_color', description='Executed **.boosterrole_color** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='boosterrole_rename')
    async def boosterrole_rename(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .boosterrole_rename', description='Executed **.boosterrole_rename** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='boosterrole_icon')
    async def boosterrole_icon(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .boosterrole_icon', description='Executed **.boosterrole_icon** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='boosterrole_base')
    async def boosterrole_base(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .boosterrole_base', description='Executed **.boosterrole_base** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='autoresponder_add')
    async def autoresponder_add(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .autoresponder_add', description='Executed **.autoresponder_add** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='autoresponder_list')
    async def autoresponder_list(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .autoresponder_list', description='Executed **.autoresponder_list** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='prefix_set')
    async def prefix_set(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .prefix_set', description='Executed **.prefix_set** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='prefix_view')
    async def prefix_view(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .prefix_view', description='Executed **.prefix_view** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(ConfigCog(bot))