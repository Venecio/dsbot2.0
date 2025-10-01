import discord
from discord import app_commands
from discord.ext import commands
import aiohttp
from datetime import datetime

class River(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="rr",
        description="Muestra el próximo partido de River Plate"
    )
    async def river_next_game(self, interaction: discord.Interaction):
        await interaction.response.defer()  # Defer para dar tiempo a la API

        TEAM_ID = "135171"  # ID correcto de River Plate
        url = f"https://www.thesportsdb.com/api/v1/json/3/eventsnext.php?id={TEAM_ID}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    await interaction.followup.send("No pude obtener la información del partido 😢")
                    return

                data = await resp.json()
                if not data.get('events'):
                    await interaction.followup.send("No encontré próximos partidos de River Plate.")
                    return

                # Filtrar el primer partido que aún no haya pasado
                today = datetime.today()
                next_game = None
                for game in data['events']:
                    game_date = datetime.strptime(game['dateEvent'], "%Y-%m-%d")
                    if game_date >= today:
                        next_game = game
                        break

                if not next_game:
                    await interaction.followup.send("No hay próximos partidos disponibles de River Plate.")
                    return

                # Obtener información del partido
                home_team = next_game['strHomeTeam']
                away_team = next_game['strAwayTeam']
                stadium = next_game.get('strVenue', 'Desconocido')
                date_event = next_game['dateEvent']
                time_event = next_game['strTime']

                # Convertir fecha y hora a formato amigable
                if time_event:
                    try:
                        date_time = datetime.strptime(f"{date_event} {time_event}", "%Y-%m-%d %H:%M:%S")
                        date_time_formatted = date_time.strftime("%d/%m/%Y %H:%M")
                    except:
                        date_time_formatted = f"{date_event} {time_event}"
                else:
                    date_time_formatted = date_event

                # Formato bonito para Discord
                message = (
                    f"⚽ **Próximo partido de River Plate** ⚽\n\n"
                    f"**Rival:** {home_team} vs {away_team}\n"
                    f"**Estadio:** {stadium}\n"
                    f"🕒 **Fecha y hora:** {date_time_formatted}\n"
                    f"¡No te lo pierdas! 🏟️"
                )

                await interaction.followup.send(message)

# Función de entrada para el Cog
async def setup(bot: commands.Bot):
    await bot.add_cog(River(bot))