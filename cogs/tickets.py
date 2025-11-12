# cogs/tickets.py

import discord
from discord.ext import commands
from discord.ui import View

# Constantes movidas para o Cog
# ⚠️ ATENÇÃO: Use o ID real!
ID_CATEGORIA_SUPORTE = 1436362507425157220
ID_CANAL_TICKET = 1436362746827505766 


class PersistentTicketView(View):

    def __init__(self):
        super().__init__(timeout=None) 

    @discord.ui.button(label='Abrir Ticket', style=discord.ButtonStyle.success, custom_id='persistent_ticket_button')
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):

        guild = interaction.guild
        member = interaction.user
        
        staff_role = discord.utils.get(guild.roles, name="iHQnft") 

        existing_ticket = discord.utils.get(guild.channels, name=f"ticket-{member.name}".lower())
        if existing_ticket:
            await interaction.response.send_message(f"Você já tem um ticket aberto: {existing_ticket.mention}", ephemeral=True)
            return

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            member: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True)
        }
        
        if staff_role:
            overwrites[staff_role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
        
        category = guild.get_channel(ID_CATEGORIA_SUPORTE)
        
        if not category or not isinstance(category, discord.CategoryChannel):
            await interaction.response.send_message("Erro: A categoria de suporte não foi encontrada. O ticket será criado fora da categoria.", ephemeral=True)
            category = None

        ticket_channel = await guild.create_text_channel(
            name=f"ticket-{member.name}".lower(), 
            category=category,
            overwrites=overwrites
        )

        await ticket_channel.send(
            f"{member.mention}, seu ticket foi aberto! O suporte ( @{staff_role.name if staff_role else 'Staff'} ) estará com você em breve. Digite sua dúvida/problema aqui."
        )
        
        await interaction.response.send_message(
            f"Seu ticket foi criado! Acesse {ticket_channel.mention}.", 
            ephemeral=True
        )


class Tickets(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        if not self.bot.get_view(PersistentTicketView.__name__):
             self.bot.add_view(PersistentTicketView())
        print("View de Ticket Persistente ativada.")


    @commands.command(name='setup_ticket')
    @commands.has_permissions(administrator=True)
    async def setup_ticket(self, ctx):
        embed = discord.Embed(
            title='Suporte - Ticket da iHQ',
            description='Clique no botão **"Abrir Ticket"** para iniciar uma conversa privada com a equipe de suporte.',
            color=discord.Color.green()
        )
        embed.set_footer(text='Todos os direitos reservados | iHQnft')
        
        await ctx.send(embed=embed, view=PersistentTicketView())

async def setup(bot):
    await bot.add_cog(Tickets(bot))