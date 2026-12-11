import discord
from discord.ext import commands
class AiGames2Cog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='ai_chat')
    async def ai_chat(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_chat', description='Executed **.ai_chat** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_ask')
    async def ai_ask(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_ask', description='Executed **.ai_ask** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_image')
    async def ai_image(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_image', description='Executed **.ai_image** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_code')
    async def ai_code(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_code', description='Executed **.ai_code** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_explain')
    async def ai_explain(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_explain', description='Executed **.ai_explain** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_translate')
    async def ai_translate(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_translate', description='Executed **.ai_translate** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_summarize')
    async def ai_summarize(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_summarize', description='Executed **.ai_summarize** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_roast')
    async def ai_roast(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_roast', description='Executed **.ai_roast** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_story')
    async def ai_story(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_story', description='Executed **.ai_story** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_poem')
    async def ai_poem(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_poem', description='Executed **.ai_poem** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_joke')
    async def ai_joke(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_joke', description='Executed **.ai_joke** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_idea')
    async def ai_idea(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_idea', description='Executed **.ai_idea** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_bio')
    async def ai_bio(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_bio', description='Executed **.ai_bio** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_email')
    async def ai_email(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_email', description='Executed **.ai_email** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_math')
    async def ai_math(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_math', description='Executed **.ai_math** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_search')
    async def ai_search(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_search', description='Executed **.ai_search** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_news')
    async def ai_news(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_news', description='Executed **.ai_news** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_horoscope')
    async def ai_horoscope(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_horoscope', description='Executed **.ai_horoscope** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_dream')
    async def ai_dream(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_dream', description='Executed **.ai_dream** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_coach')
    async def ai_coach(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_coach', description='Executed **.ai_coach** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_character')
    async def ai_character(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_character', description='Executed **.ai_character** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_roleplay')
    async def ai_roleplay(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_roleplay', description='Executed **.ai_roleplay** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_dungeon')
    async def ai_dungeon(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_dungeon', description='Executed **.ai_dungeon** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_quiz_gen')
    async def ai_quiz_gen(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_quiz_gen', description='Executed **.ai_quiz_gen** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_flashcards')
    async def ai_flashcards(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_flashcards', description='Executed **.ai_flashcards** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_interview')
    async def ai_interview(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_interview', description='Executed **.ai_interview** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_plan')
    async def ai_plan(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_plan', description='Executed **.ai_plan** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_recipe')
    async def ai_recipe(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_recipe', description='Executed **.ai_recipe** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_workout')
    async def ai_workout(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_workout', description='Executed **.ai_workout** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='ai_gift')
    async def ai_gift(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .ai_gift', description='Executed **.ai_gift** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(AiGames2Cog(bot))