import discord
from discord.ext import commands

class Privacy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @discord.app_commands.command(name="privacy", description="Muestra la Política de Privacidad")
    async def privacy(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "Leé la Política de Privacidad aquí: [https://docs.google.com/document/d/1ea-ntXsjzUQuH8Az5kyW2QJQvei2jKG_InuT3U7J1G0/edit?usp=sharing]"
        )

async def setup(bot):
    await bot.add_cog(Privacy(bot))