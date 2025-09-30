import discord
from discord.ext import commands

class Greetings(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command(name="holi", description="Responde con Holiwis!")
    async def holi(self, interaction: discord.Interaction):
        await interaction.response.send_message("Holiwis!")

async def setup(bot):
    await bot.add_cog(Greetings(bot))