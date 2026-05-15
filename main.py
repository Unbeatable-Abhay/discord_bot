import discord
from discord.ext import commands
import config
import os

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=',', intents=intents)


@bot.event
async def on_ready():
    print("Successfully started!")


@bot.event
async def on_message(msg):
    if msg.author == bot.user:
        return

    if msg.content.lower() == "lol":
        await msg.add_reaction("🤣")

    if msg.content.lower() == ".fm":
        await msg.channel.send(f"{msg.author.mention} yhi krte krte zindagi nikal jayigi 🥲")

    if msg.content == "who is best":
        if msg.author.id == 1504390221913919528:
            await msg.reply("You my master! 🤧")
            await msg.add_reaction("😉")
        else:
            await msg.reply(f"you bad, <@1504390221913919528> is best 🤧")

    await bot.process_commands(msg)


@bot.command()
async def p(ctx, amt: int):
    msg = await ctx.channel.purge(limit=amt)
    log = bot.get_channel(1504486990983463164)

    for msgs in reversed(msg):
        if msgs.content:
            await log.send(f"{msgs.content} **message deleted by-** {ctx.author.mention}\n")
        elif msgs.attachments:
            await log.send("Unable to send that msg :( \n")

    await log.send(f"Total msgs deleted: {len(msg)}")

    await ctx.message.delete()


@bot.command()
async def sm(ctx, amt: int, *, text: str):
    if amt > 1:
        for i in range(amt):
            await ctx.send(text)
    else:
        await ctx.send("Invalid count")


@bot.command()
async def poll(ctx, *, text: str):
    embed = discord.Embed(title="Poll", description=text, color=discord.Color.green())
    embed.set_author(name=f"{ctx.author}")
    embed.set_image(url="https://cdn.pfps.gg/banners/42932-ironjanson.gif")
    msg = await ctx.send(embed=embed)
    await msg.add_reaction("👍")
    await msg.add_reaction("👎")


@bot.command()
async def noob(ctx):
    embed = discord.Embed(title="Called me?",color=discord.Color.gold())
    embed.set_author(name=f"by {ctx.author.name}")
    embed.set_image(url="https://cdn.pfps.gg/banners/58853-fkimgworkkk.gif")
    embed.set_footer(text="custom")
    await ctx.reply(embed=embed)

bot.run(config.TOKEN)