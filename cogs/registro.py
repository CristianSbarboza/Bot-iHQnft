# cogs/registro.py

import discord
from discord.ext import commands
from discord.ui import View

ID_CATEGORIA_STAFF = 1436362507425157220

NOME_CARGO_CONVIDADO = "Convidado"

NOME_CARGO_STAFF = "iHQnft"

INSTRUCTIONS = {
    "ihqnft": (
        "## Verificação de Token iHQnft\n"
        "Para verificar a posse do seu token:\n"
        "1. **Informe** o endereço público da carteira que comprou os Tokens\n"
        "Obs: Caso precise transferir seu Tokens, nos informe.\n"
    ),
    "ihq": (
        "## Verificação de Token iHQ\n"
        "Para verificar a posse do seu token:\n"
        "1. **Informe** o endereço público da carteira que comprou os Tokens\n"
        "Obs: Caso precise transferir seu Tokens, nos informe.\n"
    ),
    "star_atlas": (
        "## Verificação Membro Star Atlas\n"
        "Para verificar sua afiliação, envie:\n"
        "1. **ID da sua conta** Star Atlas.\n"
        "2. **Printscreen** do seu perfil no jogo/site, mostrando seu nome de usuário e ID.\n"
        "Aguarde a validação da nossa equipe."
    ),
    "zink": (
        "## Verificação Membro Z.ink\n"
        "Para verificação, envie:\n"
        "1. **Comprovante de associação** ou acesso à plataforma Z.ink.\n"
        "2. **Seu nome de usuário** registrado na plataforma Z.ink.\n"
        "Nosso staff irá conferir os dados internamente. Não compartilhe senhas!"
    )
}


class RegistroView(View):
    def __init__(self):
        super().__init__(timeout=None)
        
    async def create_verification_channel(self, interaction: discord.Interaction, token_type: str, custom_label: str):
        """Cria o canal de verificação e envia as instruções específicas."""
        guild = interaction.guild
        member = interaction.user
        
        channel_name = f"verificar-{token_type}-{member.name}".lower()
        existing_channel = discord.utils.get(guild.channels, name=channel_name)
        if existing_channel:
            await interaction.response.send_message(f"Você já tem uma verificação aberta: {existing_channel.mention}", ephemeral=True)
            return

        category = guild.get_channel(ID_CATEGORIA_STAFF)
        staff_role = discord.utils.get(guild.roles, name=NOME_CARGO_STAFF)
        
        if not category or not isinstance(category, discord.CategoryChannel):
            await interaction.response.send_message("Erro na configuração da categoria. Avise a Staff.", ephemeral=True)
            return 
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            member: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True)
        }
        
        if staff_role:
            overwrites[staff_role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
        
        verification_channel = await guild.create_text_channel(
            name=channel_name,
            category=category,
            overwrites=overwrites
        )

        instructions = INSTRUCTIONS.get(token_type, "Nenhuma instrução específica encontrada.")
        
        staff_mention = staff_role.mention if staff_role else '@everyone'
        
        embed = discord.Embed(
            title=f"✅ Verificação de {custom_label} — {member.display_name}",
            description=instructions,
            color=discord.Color.blue()
        )
        embed.set_footer(text="Envie os documentos e aguarde a resposta da Staff.")

        await verification_channel.send(
            f"{member.mention}, sua solicitação de verificação foi criada! {staff_mention}, este membro precisa ser verificado.",
            embed=embed
        )

        await interaction.response.send_message(
            f"Seu canal de verificação para **{custom_label}** foi criado! Acesse {verification_channel.mention} na **categoria # 🛠️staff** e siga as instruções.",
            ephemeral=True
        )


    @discord.ui.button(label='Verificar token iHQnft', style=discord.ButtonStyle.secondary, custom_id='reg_btn_ihqnft')
    async def btn_ihqnft(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.create_verification_channel(interaction, 'ihqnft', 'Token iHQnft')
        
    @discord.ui.button(label='Verificar token iHQ', style=discord.ButtonStyle.secondary, custom_id='reg_btn_ihq')
    async def btn_ihq(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.create_verification_channel(interaction, 'ihq', 'Token iHQ')

    @discord.ui.button(label='Membro Star Atlas', style=discord.ButtonStyle.success, custom_id='reg_btn_staratlas')
    async def btn_staratlas(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.create_verification_channel(interaction, 'star_atlas', 'Membro Star Atlas')

    @discord.ui.button(label='Membro Z.ink', style=discord.ButtonStyle.primary, custom_id='reg_btn_zink')
    async def btn_zink(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.create_verification_channel(interaction, 'zink', 'Membro Z.ink')

class Registro(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        if not self.bot.get_view('RegistroView'):
            self.bot.add_view(RegistroView())
        print("View de Registro Persistente ativada.")


    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Atribui o cargo Convidado automaticamente."""
        guild = member.guild
        cargo_convidado = discord.utils.get(guild.roles, name=NOME_CARGO_CONVIDADO)
        
        if cargo_convidado:
            try:
                await member.add_roles(cargo_convidado)
                print(f"Cargo '{NOME_CARGO_CONVIDADO}' atribuído a {member.name}.")
            except discord.Forbidden:
                print(f"Erro ao dar cargo {NOME_CARGO_CONVIDADO}: Bot sem permissão ou hierarquia incorreta.")


    @commands.command(name='setup_registro')
    @commands.has_permissions(administrator=True)
    async def setup_registro(self, ctx):
        """Comando para postar a mensagem fixa do painel de registro."""
        embed = discord.Embed(
            title='🔑 INÍCIO DA VERIFICAÇÃO DE MEMBROS',
            description=(
                '**Seja bem-vindo(a)!** Para ter acesso completo aos canais, '
                'clique no botão que corresponde ao tipo de verificação que você deseja iniciar. '
                '\n\n*Um canal privado será criado para você enviar o que lhe for pedido e aguardar a aprovação da nossa Staff.*'
            ),
            color=discord.Color.green()
        )
        embed.set_footer(text='iHQnft Verificação de Acesso')
        
        await ctx.send(embed=embed, view=RegistroView())

async def setup(bot):
    await bot.add_cog(Registro(bot))