import discord

class SelfRolesView(discord.ui.View):
    def __init__(self, roles):
        super().__init__(timeout=None)
        self.add_item(AddRolesSelect(roles))
        self.add_item(RemoveRolesSelect(roles))


class AddRolesSelect(discord.ui.Select):
    def __init__(self, roles):
        roles = roles[:25]

        options = [discord.SelectOption(label=role.name, value=str(role.id)) for role in roles]
        super().__init__(placeholder="Escolha os cargos que deseja receber!", min_values=1, max_values=len(options), options=options, custom_id="self_roles:add")

    async def callback(self, interaction: discord.Interaction):
        try:
            await interaction.response.defer(ephemeral=True)
            member = interaction.user 
            selected_roles = []

            for role_id in self.values:
                role = interaction.guild.get_role(int(role_id))

                if role is not None:
                    selected_roles.append(role)

            if not selected_roles:
                await interaction.followup.send("Nenhum cargo válido foi encontrado. ._.", ephemeral=True)
                return

            await member.add_roles(*selected_roles)
            await interaction.followup.send("Os seus Cargos foram atribuídos! UwU.", ephemeral=True)

        except discord.Forbidden as error:
            print(error)
            await interaction.followup.send("Erro: Não tenho permissão para gerenciar esses cargos. ._.", ephemeral=True)

        except discord.HTTPException as error:
            print(error)
            await interaction.followup.send("Erro: Falha na API.", ephemeral=True)


class RemoveRolesSelect(discord.ui.Select):
    def __init__(self, roles):
        roles = roles[:25]

        options = [discord.SelectOption(label=role.name, value=str(role.id)) for role in roles]
        super().__init__(placeholder="Escolha os cargos que deseja remover!", min_values=1, max_values=len(options), options=options, custom_id="self_roles:remove")

    async def callback(self, interaction: discord.Interaction):
        try:
            await interaction.response.defer(ephemeral=True)
            member = interaction.user
            selected_roles = []

            for role_id in self.values:
                role = interaction.guild.get_role(int(role_id))

                if role is not None:
                    selected_roles.append(role)

            if not selected_roles:
                await interaction.followup.send("Nenhum cargo válido foi encontrado. ._.", ephemeral=True)
                return

            await member.remove_roles(*selected_roles)
            await interaction.followup.send("Os seus Cargos foram removidos! UwU.", ephemeral=True)

        except discord.Forbidden as error:
            print(error)
            await interaction.followup.send("Erro: Não tenho permissão para gerenciar esses cargos. ._.", ephemeral=True)

        except discord.HTTPException as error:
            print(error)
            await interaction.followup.send("Erro: Falha na API.", ephemeral=True)
