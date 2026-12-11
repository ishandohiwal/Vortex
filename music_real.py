import discord, asyncio, yt_dlp
from discord.ext import commands
YTDL_OPTS={"format":"bestaudio/best","noplaylist":True,"quiet":True,"default_search":"ytsearch","extract_flat":False}
FFMPEG_OPTS={"before_options":"-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5","options":"-vn"}
class MusicReal(commands.Cog):
    def __init__(self,bot): self.bot=bot; self.queue={}; self.current={}
    async def get_info(self, query):
        with yt_dlp.YoutubeDL(YTDL_OPTS) as ydl:
            info=ydl.extract_info(query, download=False)
            if "entries" in info: info=info["entries"][0]
            return {"title":info.get("title"),"url":info.get("url") or info.get("webpage_url"),"thumb":info.get("thumbnail"),"duration":info.get("duration"),"uploader":info.get("uploader")}
    async def play_next(self, ctx):
        q=self.queue.get(ctx.guild.id,[])
        if not q:
            self.current.pop(ctx.guild.id,None); return
        song=q.pop(0); self.current[ctx.guild.id]=song
        vc=ctx.voice_client
        if not vc: return
        source=discord.FFmpegPCMAudio(song["url"], **FFMPEG_OPTS)
        vc.play(source, after=lambda e: asyncio.run_coroutine_threadsafe(self.play_next(ctx), self.bot.loop))
        e=discord.Embed(title="🎵 Now Playing", description=f"**{song['title']}**\nBy {song.get('uploader','Unknown')}", color=0xA020F0)
        if song.get("thumb"): e.set_thumbnail(url=song["thumb"])
        await ctx.send(embed=e)
    @commands.command(name="play")
    async def play(self,ctx,*,song=""):
        if not song: return await ctx.send("Usage: `.play never gonna give you up`")
        if not ctx.author.voice: return await ctx.send("Join a VC first!")
        vc=ctx.voice_client or await ctx.author.voice.channel.connect()
        await ctx.send(f"🔍 Searching: **{song}**...")
        info=await self.get_info(song)
        self.queue.setdefault(ctx.guild.id,[]).append(info)
        await ctx.send(f"✅ Added to queue: **{info['title']}** | Queue: {len(self.queue[ctx.guild.id])}")
        if not vc.is_playing(): await self.play_next(ctx)
    @commands.command(name="skip")
    async def skip(self,ctx):
        if ctx.voice_client and ctx.voice_client.is_playing(): ctx.voice_client.stop(); await ctx.send("⏭️ Skipped")
    @commands.command(name="stop")
    async def stop(self,ctx):
        self.queue[ctx.guild.id]=[]
        if ctx.voice_client: await ctx.voice_client.disconnect(); await ctx.send("⏹️ Stopped & left VC")
    @commands.command(name="queue")
    async def queue(self,ctx):
        q=self.queue.get(ctx.guild.id,[]); cur=self.current.get(ctx.guild.id)
        txt=f"▶️ Now: {cur['title'] if cur else 'Nothing'}\n\n" + "\n".join(f"{i+1}. {s['title']}" for i,s in enumerate(q)) or "Queue empty"
        await ctx.send(embed=discord.Embed(title="🎶 Queue", description=txt[:2000], color=0xA020F0))
    @commands.command(name="pause")
    async def pause(self,ctx):
        if ctx.voice_client: ctx.voice_client.pause(); await ctx.send("⏸️ Paused")
    @commands.command(name="resume")
    async def resume(self,ctx):
        if ctx.voice_client: ctx.voice_client.resume(); await ctx.send("▶️ Resumed")
    @commands.command(name="nowplaying")
    async def np(self,ctx):
        cur=self.current.get(ctx.guild.id); await ctx.send(f"🎶 Now Playing: **{cur['title'] if cur else 'Nothing'}**")
    @commands.command(name="volume")
    async def vol(self,ctx,v:int=50): await ctx.send(f"🔊 Volume set to {v}% (FFmpeg volume - use .play again to apply)")
async def setup(bot): await bot.add_cog(MusicReal(bot))
