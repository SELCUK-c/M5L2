from config import *
from logic import *
import discord
from discord.ext import commands
from config import TOKEN

# Veri tabanı yöneticisini başlatma
manager = DB_Map("database.db")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot başlatıldı!")

@bot.command()
async def start(ctx: commands.Context):
    await ctx.send(f"Merhaba, {ctx.author.name}. Mevcut komutların listesini keşfetmek için !help_me yazın.")

@bot.command()
async def help_me(ctx: commands.Context):
    await ctx.send(
        # Kullanılabilir komutların listesini gösterecek olan komutu yazın.
    )

@bot.command()
async def show_city(ctx: commands.Context, *, city_name=""):
    # Belirtilen şehirle birlikte haritayı gösterecek komutu yazın.
    if not city_name:
        await ctx.send("Hatalı format. Lütfen şehir adını İngilizce olarak ve komuttan sonra bir boşluk bırakarak girin.")
        return
    manager.create_graph("map.png", [city_name])
    await ctx.send(file = discord.File("map.png"))


@bot.command()
async def show_my_cities(ctx: commands.Context):
        cities = manager.select_cities(ctx.author.id)
        if cities:
            manager.create_graph("my_cities.png", cities)
            await ctx.send(file=discord.File("my_cities.png"))
        else:
            await ctx.send("Henüz şehir eklemediniz. !remember_city komutunu kullanarak şehir ekleyebilirsiniz.")
        # Kullanıcının şehirleriyle birlikte haritayı gösterecek komutu yazın

@bot.command()
async def remember_city(ctx: commands.Context, *, city_name=""):
    if manager.add_city(ctx.author.id, city_name):  # Şehir adının format uygunluğunu kontrol etme. Başarılıysa şehri kaydet!
        await ctx.send(f'{city_name} şehri başarıyla kaydedildi!')
    else:
        await ctx.send("Hatalı format. Lütfen şehir adını İngilizce olarak ve komuttan sonra bir boşluk bırakarak girin.")

if __name__ == "__main__":
    bot.run(TOKEN)