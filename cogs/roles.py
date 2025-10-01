import discord
from discord import app_commands
from discord.ext import commands
import json
import os

CHANNEL_ID = 1422788679486668874  # ID del canal del panel
DATA_FILE = "autorol_message.json"

EMOJIS_ROLES = {
    "🍰": "Bizcochuelo",
    "🥧": "Pastafrola",
    "🍮": "Budin de pan",
    "🥟": "Pastel de papa",
    "🌻": "Pipas"
}

class Roles(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.message_id = None
        self.load_message_id()

    def load_message_id(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.message_id = data.get("message_id")

    def save_message_id(self, message_id):
        with open(DATA_FILE, "w") as f:
            json.dump({"message_id": message_id}, f)
        self.message_id = message_id

    @app_commands.command(name="autorol", description="Crea el panel de autorol de comidas")
    async def autorol(self, interaction: discord.Interaction):
        # Defer para evitar error 404 (pensando…)
        await interaction.response.defer(ephemeral=True)

        canal = self.bot.get_channel(CHANNEL_ID)
        if canal is None:
            return

        guild = canal.guild

        # Crear roles automáticamente si no existen
        for rol_nombre in EMOJIS_ROLES.values():
            rol = discord.utils.get(guild.roles, name=rol_nombre)
            if rol is None:
                await guild.create_role(name=rol_nombre)

        # Embed del panel
        embed = discord.Embed(
            title="Panel de Comidas",
            description="Reacciona con un emoji para obtener tu rol:",
            color=discord.Color.green()
        )

        for emoji, rol_nombre in EMOJIS_ROLES.items():
            embed.add_field(name=rol_nombre, value=emoji, inline=True)

        mensaje = await canal.send(embed=embed)
        self.save_message_id(mensaje.id)

        for emoji in EMOJIS_ROLES.keys():
            await mensaje.add_reaction(emoji)

        # Finalizar interacción sin mostrar mensaje al usuario
        await interaction.followup.send(content="✅", ephemeral=True)

    async def assign_remove_role(self, payload: discord.RawReactionActionEvent, add=True):
        if payload.message_id != self.message_id:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if guild is None:
            return

        rol_nombre = EMOJIS_ROLES.get(str(payload.emoji))
        if rol_nombre is None:
            return

        rol = discord.utils.get(guild.roles, name=rol_nombre)
        if rol is None:
            return

        try:
            miembro = await guild.fetch_member(payload.user_id)
        except discord.NotFound:
            return
        if miembro.bot:
            return

        if add:
            # ⚡ Quitar todos los roles del panel que tenga
            roles_a_quitar = [discord.utils.get(guild.roles, name=r) 
                              for r in EMOJIS_ROLES.values() 
                              if discord.utils.get(guild.roles, name=r) in miembro.roles]
            if roles_a_quitar:
                await miembro.remove_roles(*roles_a_quitar)
            # Asignar solo el rol seleccionado
            await miembro.add_roles(rol)
        else:
            # Si quita la reacción, eliminar ese rol
            await miembro.remove_roles(rol)

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload: discord.RawReactionActionEvent):
        await self.assign_remove_role(payload, add=True)

    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload: discord.RawReactionActionEvent):
        await self.assign_remove_role(payload, add=False)


async def setup(bot: commands.Bot):
    await bot.add_cog(Roles(bot))
