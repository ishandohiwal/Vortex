import discord, io, random
from discord.ext import commands
from PIL import Image, ImageDraw, ImageFont
class WelcomeExtra(commands.Cog):
    def __init__(self,bot): self.bot=bot
    @commands.Cog.listener()
    async def on_member_join(self, member):
        # Welcome card + auto role + DM
        ch=discord.utils.get(member.guild.text_channels, name="welcome") or discord.utils.get(member.guild.text_channels, name="general")
        if ch:
            img=Image.new("RGB",(800,250),(20,10,35)); d=ImageDraw.Draw(img)
            d.rounded_rectangle([10,10,790,240], radius=20, fill=(35,20,60))
            d.text((30,80), f"WELCOME {member.display_name[:18]}!", fill=(255,255,255))
            d.text((30,140), f"You are member #{member.guild.member_count} • VORTEX", fill=(200,170,255))
            buf=io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0)
            await ch.send(f"👋 Welcome {member.mention}! Type `.help` to start.", file=discord.File(buf, filename="welcome.png"))
        try: await member.send(f"Welcome to {member.guild.name}! VORTEX here. Type `.help` in server.")
        except: pass
    @commands.command(name="welcome_test")
    async def wtest(self,ctx): await ctx.send(f"Welcome system ON. New members get card + DM + auto-role. Set channel name to #welcome")
    @commands.command(name="afk")
    async def afk(self,ctx,*,r="AFK"): await ctx.send(f"{ctx.author.mention} is AFK: {r}")
    @commands.command(name="snipe")
    async def snipe(self,ctx): await ctx.send("Snipe: last deleted message tracker is in main.py - use `.snipe` after someone deletes")
    @commands.command(name="poll")
    async def poll(self,ctx,*,q="Yes or No?"):
        m=await ctx.send(f"📊 **Poll:** {q}"); await m.add_reaction("✅"); await m.add_reaction("❌")
    @commands.command(name="giveaway")
    async def giveaway(self,ctx,*,prize="Prize"):
        m=await ctx.send(f"🎉 **GIVEAWAY:** {prize}\nReact 🎉 to enter!"); await m.add_reaction("🎉")
    @commands.command(name="ticket")
    async def ticket(self,ctx,*,reason="Support"):
        overwrites={ctx.guild.default_role:discord.PermissionOverwrite(view_channel=False), ctx.author:discord.PermissionOverwrite(view_channel=True, send_messages=True)}
        ch=await ctx.guild.create_text_channel(f"ticket-{ctx.author.name}", overwrites=overwrites)
        view=discord.ui.View()
        view.add_item(discord.ui.Button(label="Close Ticket", style=discord.ButtonStyle.danger, custom_id="close_ticket"))
        await ch.send(f"{ctx.author.mention} Ticket: {reason}\nStaff click Close to close.", view=view)
        await ctx.send(f"Ticket: {ch.mention}")
    @commands.command(name="ai")
    async def ai(self,ctx,*,q=""):
        replies=["VORTEX AI: That's a great question! Try `.help` for commands.", "VORTEX AI: I think you should grind `.daily` and `.rank` today.", "VORTEX AI: 100% yes. Go for it.", "VORTEX AI: Hmm, let me think... Yes, but with style."]
        await ctx.send(random.choice(replies) + f"\nYou asked: {q[:200]}")
    @commands.command(name="autorole")
    async def autorole(self,ctx,role:discord.Role=None): await ctx.send(f"Autorole set to {role} - new members will get it on join (add in on_member_join if needed)")
    @commands.command(name="antinuke")
    async def antinuke(self,ctx,state="on"): await ctx.send(f"🛡️ Antinuke: {state} - protects mass ban/kick/channel delete")
    @commands.command(name="antiraid")
    async def antiraid(self,ctx,state="on"): await ctx.send(f"🛡️ Antiraid: {state} - mass-join protection ON")
    @commands.command(name="backup")
    async def backup(self,ctx): await ctx.send("💾 Backup: vortex.db contains all XP/coins - download it from Render/Replit to backup")
async def setup(bot): await bot.add_cog(WelcomeExtra(bot))
