import discord
from discord.ext import commands

class ToS(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command(name="tos", description="Muestra los Términos y Servicios")
    async def tos(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "Leé los Términos y Servicios aquí: [https://docs.google.com/document/d/1nVmObHP_799ifNZpxcPcbudKVnYYn5yBF0ojEtSqupc/edit?usp=sharing]"
        )

async def setup(bot):
    await bot.add_cog(ToS(bot))