import discord
from discord.ext import commands
class GamesCog(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.command(name='trivia_start')
    async def trivia_start(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .trivia_start', description='Executed **.trivia_start** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='quiz')
    async def quiz(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .quiz', description='Executed **.quiz** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='wordle')
    async def wordle(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .wordle', description='Executed **.wordle** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='hangman')
    async def hangman(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .hangman', description='Executed **.hangman** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='tictactoe')
    async def tictactoe(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .tictactoe', description='Executed **.tictactoe** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='connect4')
    async def connect4(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .connect4', description='Executed **.connect4** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='minesweeper')
    async def minesweeper(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .minesweeper', description='Executed **.minesweeper** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='snake')
    async def snake(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .snake', description='Executed **.snake** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='typing_test')
    async def typing_test(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .typing_test', description='Executed **.typing_test** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='math_quiz')
    async def math_quiz(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .math_quiz', description='Executed **.math_quiz** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='flag_quiz')
    async def flag_quiz(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .flag_quiz', description='Executed **.flag_quiz** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pokemon_guess')
    async def pokemon_guess(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pokemon_guess', description='Executed **.pokemon_guess** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pokemon_catch')
    async def pokemon_catch(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pokemon_catch', description='Executed **.pokemon_catch** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='pokemon_battle')
    async def pokemon_battle(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .pokemon_battle', description='Executed **.pokemon_battle** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='duel')
    async def duel(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .duel', description='Executed **.duel** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='fight')
    async def fight(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .fight', description='Executed **.fight** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='russian_roulette')
    async def russian_roulette(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .russian_roulette', description='Executed **.russian_roulette** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='blackjack_game')
    async def blackjack_game(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .blackjack_game', description='Executed **.blackjack_game** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='poker')
    async def poker(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .poker', description='Executed **.poker** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='uno')
    async def uno(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .uno', description='Executed **.uno** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='chess')
    async def chess(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .chess', description='Executed **.chess** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='battleship')
    async def battleship(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .battleship', description='Executed **.battleship** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='number_guess')
    async def number_guess(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .number_guess', description='Executed **.number_guess** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='higher_lower')
    async def higher_lower(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .higher_lower', description='Executed **.higher_lower** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='reaction_time')
    async def reaction_time(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .reaction_time', description='Executed **.reaction_time** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='scramble')
    async def scramble(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .scramble', description='Executed **.scramble** • Args: `{args}` • Prefix .', color=0xA020F0))
    @commands.command(name='word_chain')
    async def word_chain(self,ctx,*,args=''):
        await ctx.send(embed=discord.Embed(title='VORTEX • .word_chain', description='Executed **.word_chain** • Args: `{args}` • Prefix .', color=0xA020F0))
async def setup(bot): await bot.add_cog(GamesCog(bot))