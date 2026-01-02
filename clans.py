import requests
import time
import disnake
from pymongo import MongoClient
import pymongo
from disnake import File, ButtonStyle
from disnake.ui import Button, View
from disnake import components
from PIL import Image, ImageChops, ImageDraw, ImageFont
import io
import asyncio
from io import BytesIO
import time
import random
from datetime import datetime, timedelta
from datetime import date
from delorean import Delorean
import disnake
import config
from config import *
from disnake.ext import commands, tasks
import os
bot = commands.Bot(command_prefix="!", intents=disnake.Intents.all())
bot.remove_command('help')
test_guild = 1112739235741573152
client = pymongo.MongoClient(
    "mongodb+srv://clans:clans@clans.fi8pc3i.mongodb.net/?retryWrites=true&w=majority")
coll = client.lan.balance
m = client.lan.balance
tr = client.lan.transiction
mar = client.lan.lhistory
loves = client.lan.loves
clans = client.lan.clans


async def fu(interaction):
    embed = disnake.Embed(
        description=f"{interaction.user.mention}, Ви **не можете** використовувати цю **кнопку.**", color=0x2F3136)
    await interaction.send(embed=embed, ephemeral=True)


class ButtonPaginato:
    def __init__(
        self,
        segments,
        title="",
        color=0x000000,
        prefix="",
        suffix="",
        target_page=1,
        timeout=300,
        button_style=disnake.ButtonStyle.gray,
        invalid_user_function=fu,
    ):
        self.embeds = []
        self.current_page = target_page
        self.timeout = timeout
        self.button_style = button_style
        self.invalid_user_function = invalid_user_function

        for segment in segments:
            if isinstance(segment, disnake.Embed):
                self.embeds.append(segment)
            else:
                x = disnake.Embed(title=title, color=color,
                                  description=prefix + segment)

                x.set_thumbnail(url=suffix)
                self.embeds.append(x)

        if self.current_page > len(segments) or self.current_page < 1:
            self.current_page = 1

        class PaginatorView(disnake.ui.View):
            def __init__(this, interaction):
                super().__init__()

                this.timeout = self.timeout
                this.interaction = interaction

            async def on_timeout(this):
                for button in this.children:
                    button.disabled = True
                await this.interaction.edit_original_message(embed=self.embeds[self.current_page-1], view=this)
                return await super().on_timeout()

            def update_page(this):
                for button in this.children:
                    if button.label:
                        if button.label.strip() != "":
                            button.label = f"Сторінка {self.current_page}/{len(self.embeds)}"

            @disnake.ui.button(emoji="<:left:1048306852691202058>", style=self.button_style, disabled=True if len(self.embeds) == 1 else False)
            async def previous_button(this, _, button_interaction):
                if button_interaction.user != this.interaction.user:
                    await self.invalid_user_function(button_interaction)
                    return

                self.current_page -= 1
                if self.current_page < 1:
                    self.current_page = int(1)
                this.update_page()
                await button_interaction.response.edit_message(embed=self.embeds[self.current_page-1], view=this)

            @disnake.ui.button(emoji="<:trash:1048306861478264863>", style=disnake.ButtonStyle.grey)
            async def previous_buttons(this, _, button_interaction):
                if button_interaction.author != this.interaction.author:
                    await self.invalid_user_function(button_interaction)
                    return
                await this.interaction.delete_original_message()

            @disnake.ui.button(emoji="<:right:1048306859628564520>", style=self.button_style, disabled=True if len(self.embeds) == 1 else False)
            async def next_button(this, _, button_interaction):
                if button_interaction.user != this.interaction.user:
                    await self.invalid_user_function(button_interaction)
                    return

                self.current_page += 1
                if self.current_page > len(self.embeds):
                    self.current_page = len(self.embeds)
                this.update_page()
                await button_interaction.response.edit_message(embed=self.embeds[self.current_page-1], view=this)

        self.view = PaginatorView

    async def start(self, interaction, ephemeral=False, deferred=False):
        if not deferred:
            await interaction.response.send_message(embed=self.embeds[self.current_page-1], view=self.view(interaction), ephemeral=ephemeral)
        else:
            await interaction.edit_original_message(embed=self.embeds[self.current_page-1], view=self.view(interaction))


async def return_mesto(member_id):
    finds = clans.find(limit=2000).sort("online", -1)
    finds = list(finds)
    try:
        if finds:
            find = clans.find_one({"owner_id": member_id})
            if find:
                index = finds.index(find)+1
                if index > 1000:
                    return index
                else:
                    return index
            else:
                return index
        else:
            return 'Помилка'
    except:
        return '100'


def circle(pfp, size=(250, 250)):

    pfp = pfp.resize(size, Image.ANTIALIAS).convert("RGBA")

    bigsize = (pfp.size[0] * 3, pfp.size[1] * 3)
    mask = Image.new('L', bigsize, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0) + bigsize, fill=255)
    mask = mask.resize(pfp.size, Image.ANTIALIAS)
    mask = ImageChops.darker(mask, pfp.split()[- 1])
    pfp.putalpha(mask)
    return pfp


async def get_mem(members, interaction):
    try:
        uid = str(members).split("@")[1].split(">")[0]
    except:
        uid = members
    member = interaction.guild.get_member(uid)
    return member


def circle(pfp, size=(250, 250)):

    pfp = pfp.resize(size, Image.ANTIALIAS).convert("RGBA")

    bigsize = (pfp.size[0] * 3, pfp.size[1] * 3)
    mask = Image.new('L', bigsize, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0) + bigsize, fill=255)
    mask = mask.resize(pfp.size, Image.ANTIALIAS)
    mask = ImageChops.darker(mask, pfp.split()[- 1])
    pfp.putalpha(mask)
    return pfp


class clan_button_back(disnake.ui.View):
    def __init__(self, find, bot, member: disnake.Member):
        self.find = find
        self.bot = bot
        self.member = member
        super().__init__(timeout=None)

    @disnake.ui.button(label="Назад", style=ButtonStyle.gray)
    async def bu1(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        role = interaction.guild.get_role(self.find['role'])
        emb = disnake.Embed(
            title=f'Управління Кланом — {self.find["room_name"]}',
            description=f'Дата створення: <t:{self.find["time_create"]}:F>\nСлоти: **{len(role.members)} / 30**\nСтворювач: <@{self.find["owner_id"]}>\nРоль: <@&{self.find["role"]}>', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.response.edit_message(embed=emb, view=clan_button(self.find, self.bot, self.member))


class clan_button2(disnake.ui.View):
    def __init__(self, find, bot, member: disnake.Member):
        self.find = find
        self.bot = bot
        self.member = member
        super().__init__(timeout=None)

    @disnake.ui.button(label="Запросити в клан", style=ButtonStyle.gray, row=1)
    async def bu1(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        role = interaction.guild.get_role(self.find['role'])
        if len(role.members) >= 30:
            embed = disnake.Embed(title="Запросити в клан", description=f"{interaction.author.mention}, **перевищено** ліміт **учасників**.",  color=0x2f3136).set_thumbnail(
                url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
        else:
            emb = disnake.Embed(
                title='Запросити учасника в клан',
                description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=emb, view=None)
            try:
                res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
                await res.delete()
                id_mem = res.content \
                    .replace("<", "") \
                    .replace("@", "") \
                    .replace("!", "") \
                    .replace(">", "")
                try:
                    member = await interaction.guild.fetch_member(int(id_mem))
                except:
                    emb = disnake.Embed(
                        title='Помилка!',
                        description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    raise
                if member.bot:
                    embed = disnake.Embed(title="Запросити учасника в клан",
                                          description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(title="Запросити учасника в клан",
                                          description=f"{interaction.author.mention}, Ви **не можете** запросити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                channel = interaction.guild.get_channel(
                    int(self.find['channel']))
                if member:
                    role = interaction.guild.get_role(self.find['role'])
                    if role in member.roles:
                        emb = disnake.Embed(
                            title='Запросити учасника в клан',
                            description=f'{interaction.author.mention}, у {member.mention} **вже є** роль клану <#{self.find["channel"]}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        post = {
                            "id": member.id,
                            "online": 0,
                            "pair": "Відсутня",
                            "clan": "Відсутній",
                            "balance": 0,
                            "rooms": [],
                            "clan_room_id": 0,
                            "message": 0,
                            "status": "Відсутній"

                        }
                        if coll.count_documents({"id": member.id}) == 0:
                            coll.insert_one(post)
                        if int(m.find_one({"id": member.id})['clan_room_id']) != 0:
                            emb = disnake.Embed(
                                title='Запросити учасника в клан',
                                description=f'{interaction.author.mention}, у {member.mention} **вже є** роль клану <#{self.find["channel"]}>', color=0x2f3136
                            )
                            emb.set_thumbnail(
                                url=interaction.author.display_avatar)
                            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        else:

                            emb = disnake.Embed(
                                title='Запросити учасника в клан',
                                description=f'{interaction.author.mention}, {member.mention} **був** успішно **запрошений** в клан <#{self.find["channel"]}>', color=0x2f3136
                            )
                            emb.set_thumbnail(
                                url=interaction.author.display_avatar)
                            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                            #print(self.find["channel"])
                            clanch = self.bot.get_channel(self.find["channel"])
                            #print(clanch.name)
                            coll.update_one({"id": member.id}, {"$set": {"clan": clanch.name, "clan_room_id": channel.id}})
                            await member.add_roles(role)
                            await channel.set_permissions(member, connect=True, view_channel=True)
                else:
                    emb = disnake.Embed(
                        title='Помилка!',
                        description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            except asyncio.TimeoutError:
                emb = disnake.Embed(
                    title='Запросити учасника в клан',
                    description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Виключити з клану", style=ButtonStyle.gray, row=1)
    async def bu12(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return

        channel = interaction.guild.get_channel(int(self.find['channel']))
        emb = disnake.Embed(
            title='Виключити з клану',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, Ви **не можете** виключити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(self.find['role'])
                if role in member.roles:
                    emb = disnake.Embed(
                        title='Виключити з клану',
                        description=f'{interaction.author.mention}, {member.mention} **Був** успішно **виключений** з клану <#{channel.id}>', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    
                    embm = disnake.Embed(
                        title = "Сповіщення",
                        description = f"{member.mention}, вас було виключено з клану **{role.name}** користувачем {interaction.author.mention}",
                        color = 0x2f3136
                    )

                    embm.set_thumbnail(url=member.display_avatar)
                    
                    await member.send(embed=emb)
                    
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    await channel.set_permissions(member, connect=False, view_channel=False)
                    coll.update_one({"id": member.id}, {
                                    "$set": {"clan_room_id": 0}})
                    for i in clans.find({"manage_id": member.id, "guild_id": interaction.guild.id, "prava": 1}):
                        clans.delete_one(i)
                    try:
                        await member.remove_roles(role)
                    except:
                        pass
                else:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, **Не** знаходиться в **вашому** клані. ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Виключити з клану',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Додати співвласника", style=ButtonStyle.gray, disabled=True, row=1)
    async def bu122(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        okss = []
        for i in clans.find({"channel": channel.id, "prava": 1}):
            okss.append(i)
        if len(okss) == 1:
            emb = disnake.Embed(
                title='Додати співвласника',
                description=f'{interaction.author.mention}, **Ви** перевищили **ліміт** співвласників.', color=0x2f3136
            )
            emb.set_thumbnail(
                url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            return
        emb = disnake.Embed(
            title='Додати співвласника',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.response.edit_message(embed=emb, components=[])
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Додати співвласника", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Додати співвласника", description=f"{interaction.author.mention}, Ви **не можете** додати **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(self.find['role'])
                if role in member.roles:
                    finds = clans.find_one(
                        {"guild_id": member.guild.id, "prava": 1, "room_name": self.find['room_name']})
                    if finds:
                        emb = disnake.Embed(
                            title='Додати співвласника',
                            description=f'{interaction.author.mention}, користувач {member.mention} вже є **Співвласником** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        emb = disnake.Embed(
                            title='Додати співвласника',
                            description=f'{interaction.author.mention}, ви **надали** користувачу {member.mention} **Співвласника** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        oks = []
                        for i in clans.find({"manage_id": member.id, "guild_id": interaction.guild.id}):
                            oks.append(i)
                        zx = len(oks)

                        post = {
                            "manage_id": member.id,
                            "prava": 1,
                            "channel": channel.id,
                            "role": role.id,
                            "guild_id": interaction.guild.id,
                            "counte": zx + 1,
                            "room_name": self.find['room_name']
                        }
                        clans.insert_one(post)
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Додати співвласника',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Видалити співвласника", style=ButtonStyle.gray, disabled=True, row=2)
    async def bu1222(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        emb = disnake.Embed(
            title='Видалити співвласника',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            num1 = self.find
            self.l_room = clans
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Видалити співвласника", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Видалити співвласника", description=f"{interaction.author.mention}, Ви **не можете** видалити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(num1['role'])
                if role in member.roles:
                    finds = self.l_room.find_one(
                        {"manage_id": member.id, "guild_id": interaction.guild.id, "prava": 1})
                    if not finds:
                        emb = disnake.Embed(
                            title='Видалити співвласника',
                            description=f'{interaction.author.mention}, користувач {member.mention} **не** є **Співвласником** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        emb = disnake.Embed(
                            title='Видалити співвласника',
                            description=f'{interaction.author.mention}, ви **видалили** з користувача {member.mention} **Співвласника** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        self.l_room.delete_one(finds)
                else:
                    emb = disnake.Embed(
                        title='Видалити співвласника',
                        description=f'{interaction.author.mention}, **Не** знаходиться в **клані.**', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Видалити співвласника',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Змінити назву", style=ButtonStyle.gray, disabled=True, row=2)
    async def bu1222zx(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        num1 = self.find
        self.l_room = clans
        emb = disnake.Embed(
            title='Змінити назву клану',
            description=f'{interaction.author.mention}, **введіть** нову назву.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            name = res.content
            await channel.edit(name=f'{name}')
            self.l_room.update_one({"room_name": num1['room_name']}, {
                                   "$set": {"room_name": name}})
            emb5 = disnake.Embed(
                title='Змінити назву клану',
                description=f'{interaction.author.mention}, **Ви** успішно **змінили** назву клану на: **{name}**.', color=0x2f3136
            )
            emb5.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb5, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Змінити назву клану',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Змінити колір", style=ButtonStyle.gray, disabled=True, row=2)
    async def bu1222zxzxhj(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return

        channel = interaction.guild.get_channel(int(self.find['channel']))
        num1 = self.find
        self.l_room = clans
        emb = disnake.Embed(
            title='Змінити колір',
            description=f'{interaction.author.mention}, **введіть** новий колір.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)

        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            col = res.content
            colors = col\
                .replace("#", "")
            role = interaction.guild.get_role(num1['role'])
            color = int(f"{colors}", 16)
            await role.edit(color=disnake.Color(color))
            emb = disnake.Embed(
                title='Змінити колір',
                description=f'{interaction.author.mention}, **Ви** успішно **змінили** колір **клану** на **{col}**.', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Зміна Кольору Ролі',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Закрити", style=ButtonStyle.red, row=3)
    async def bu1222zxzx(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        await interaction.delete_original_message()


class clan_button(disnake.ui.View):
    def __init__(self, find, bot, member: disnake.Member):
        self.find = find
        self.bot = bot
        self.member = member
        super().__init__(timeout=None)

    @disnake.ui.button(label="Запросити в клан", style=ButtonStyle.gray, row=1)
    async def bu1(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        role = interaction.guild.get_role(self.find['role'])
        if len(role.members) >= 30:
            embed = disnake.Embed(title="Запросити в клан", description=f"{interaction.author.mention}, **перевищено** ліміт **учасників**.",  color=0x2f3136).set_thumbnail(
                url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
        else:
            emb = disnake.Embed(
                title='Запросити учасника в клан',
                description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=emb, view=None)
            try:
                res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
                await res.delete()
                id_mem = res.content \
                    .replace("<", "") \
                    .replace("@", "") \
                    .replace("!", "") \
                    .replace(">", "")
                try:
                    member = await interaction.guild.fetch_member(int(id_mem))
                except:
                    emb = disnake.Embed(
                        title='Помилка!',
                        description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    raise
                if member.bot:
                    embed = disnake.Embed(title="Запросити учасника в клан",
                                          description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(title="Запросити учасника в клан",
                                          description=f"{interaction.author.mention}, Ви **не можете** запросити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                channel = interaction.guild.get_channel(
                    int(self.find['channel']))
                if member:
                    role = interaction.guild.get_role(self.find['role'])
                    if role in member.roles:
                        emb = disnake.Embed(
                            title='Запросити учасника в клан',
                            description=f'{interaction.author.mention}, у {member.mention} **вже є** роль клану <#{self.find["channel"]}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        post = {
                            "id": member.id,
                            "online": 0,
                            "pair": "Відсутня",
                            "clan": "Відсутній",
                            "balance": 0,
                            "rooms": [],
                            "clan_room_id": 0,
                            "message": 0,
                            "status": "Відсутній"

                        }
                        if coll.count_documents({"id": member.id}) == 0:
                            coll.insert_one(post)
                        if int(m.find_one({"id": member.id})['clan_room_id']) != 0:
                            emb = disnake.Embed(
                                title='Запросити учасника в клан',
                                description=f'{interaction.author.mention}, у {member.mention} **вже є** роль клану <#{self.find["channel"]}>', color=0x2f3136
                            )
                            emb.set_thumbnail(
                                url=interaction.author.display_avatar)
                            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        else:

                            emb = disnake.Embed(
                                title='Запросити учасника в клан',
                                description=f'{interaction.author.mention}, {member.mention} **був** успішно **запрошений** в клан <#{self.find["channel"]}>', color=0x2f3136
                            )
                            emb.set_thumbnail(
                                url=interaction.author.display_avatar)
                            msg = await interaction.edit_original_message(embed=emb)
                            #print(self.find["channel"])

                            bud = View(timeout=100)
                            accept = Button(label='Так')
                            cancel = Button(label='Ні')
                            bud.add_item(accept)
                            bud.add_item(cancel)

                            emb1 = disnake.Embed(
                                title=f'Запрошення в клан',
                                description=f'{interaction.user.mention}, ви впевнені що хочете запросити {member.mention} в клан?', color=0x2f3136)
                            emb1.set_thumbnail(
                                url=interaction.user.display_avatar)
                            emb1.set_footer(
                                text=f'Якщо у користувача закриті лс, Ви отримаєте повідомлення про це в лс.')
                            await msg.edit(embed=emb1, view=bud)  

                            async def accept_button_(push):
                                if push.author != interaction.author:
                                    pass
                                    return

                                emb1 = disnake.Embed(
                                    title = "Запрошення в клан",
                                    description = f"{interaction.user.mention}, ваше запрошення успішно було відправлено користувачу {member.mention}", 
                                    color=0x2f3136
                                )

                                emb1.set_thumbnail(url=interaction.user.display_avatar)
                                await msg.edit(embed=emb1, view=None)

                                # ======

                                buds = View(timeout=300)
                                accepts = Button(label='Так')
                                cancels = Button(label='Ні')
                                buds.add_item(accepts)
                                buds.add_item(cancels)
                                # =======
                                emb = disnake.Embed(
                                    title='Запрошення в клан',
                                    description=f'{member.mention}, користувач {interaction.user.mention} відправив **вам** запрошення вступити в клан!', color=0x2f3136)
                                emb.set_thumbnail(url=member.avatar)
                                try:
                                    msg_mem = await member.send(embed=emb, view=buds)
                                except:
                                    await interaction.user.send(f'**Не вдалося** відправити вашу пропозицію про вступ в клан користувачу {member.mention} в лс! Можливо у нього воно закрите!')
                                # =====

                                async def accepts_button_(push):
                                    if push.author != member:
                                        pass
                                        return

                                    clanch = self.bot.get_channel(self.find["channel"])
                                    #print(clanch.name)
                                    coll.update_one({"id": member.id}, {"$set": {"clan": clanch.name, "clan_room_id": channel.id}})
                                    await member.add_roles(role)
                                    await channel.set_permissions(member, connect=True, view_channel=True)

                                    emb = disnake.Embed(
                                        title='Запрошення в клан',
                                        description=f'{member.mention}, Ви успішно **вступили** в клан, в який вас запросив(-ла) {interaction.user.mention}!', color=0x2f3136)
                                    emb.set_thumbnail(url=member.avatar)

                                    emb1 = disnake.Embed(
                                        title='Запрошення в клан',
                                        description=f'{interaction.user.mention}, користувач {member.mention} вступив у ваш клан', color=0x2f3136)
                                    emb1.set_thumbnail(url=member.avatar)
                                    await msg_mem.edit(embed=emb, view=None)
                                    await msg.edit(embed=emb1, view=None)
                                    # =====

                                accepts.callback = accepts_button_

                                async def cancels_button_(push):
                                    if push.author != member:
                                        pass
                                        return
                                    emb = disnake.Embed(
                                        title='Запрошення в клан',
                                        description=f'{member.mention}, Ви **відмовилися** від пропозиції {interaction.user.mention} вступити в клан!', color=0x2f3136)
                                    emb.set_thumbnail(url=member.avatar)
                                    await msg_mem.edit(embed=emb, view=None)
                                    # ====
                                    emb = disnake.Embed(
                                        title='Запрошення в клан',
                                        description=f'{interaction.user.mention}, користувач {member.mention} **відмовив** вам у запрошенні в клан!', color=0x2f3136)
                                    emb.set_thumbnail(url=member.avatar)
                                    await interaction.user.send(embed=emb)
                                    await msg.edit(embed=emb, view=None)
                                cancels.callback = cancels_button_

                            async def cancel_button_(push):
                                if push.author != interaction.author:
                                    pass
                                    return
                                emb = disnake.Embed(
                                    title='Запрошення в клан',
                                    description=f'{interaction.user.mention}, **Ви** скасували запрошення користувачу {member.mention}!', color=0x2f3136)
                                emb.set_thumbnail(
                                    url=interaction.user.display_avatar)
                                await msg.edit(embed=emb, view=None)
                            cancel.callback = cancel_button_
                            accept.callback = accept_button_
                else:
                    emb = disnake.Embed(
                        title='Помилка!',
                        description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            except asyncio.TimeoutError:
                emb = disnake.Embed(
                    title='Запросити учасника в клан',
                    description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Виключити з клану", style=ButtonStyle.gray, row=1)
    async def bu12(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return

        channel = interaction.guild.get_channel(int(self.find['channel']))
        emb = disnake.Embed(
            title='Виключити з клану',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, Ви **не можете** виключити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(self.find['role'])
                if role in member.roles:
                    emb = disnake.Embed(
                        title='Виключити з клану',
                        description=f'{interaction.author.mention}, {member.mention} **Був** успішно **виключений** з клану <#{channel.id}>', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    await channel.set_permissions(member, connect=False, view_channel=False)
                    coll.update_one({"id": member.id}, {
                                    "$set": {"clan": "Відсутній", "clan_room_id": 0}})
                    for i in clans.find({"manage_id": member.id, "guild_id": interaction.guild.id, "prava": 1}):
                        clans.delete_one(i)
                    try:
                        await member.remove_roles(role)
                    except:
                        pass
                else:
                    embed = disnake.Embed(
                        title="Виключити з клану", description=f"{interaction.author.mention}, **Не** знаходиться в **вашому** клані. ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Виключити з клану',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Додати співвласника", style=ButtonStyle.gray, row=1)
    async def bu122(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        okss = []
        for i in clans.find({"channel": channel.id, "prava": 1}):
            okss.append(i)
        if len(okss) == 1:
            emb = disnake.Embed(
                title='Додати співвласника',
                description=f'{interaction.author.mention}, **Ви** перевищили **ліміт** співвласників.', color=0x2f3136
            )
            emb.set_thumbnail(
                url=interaction.author.display_avatar)
            await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            return
        emb = disnake.Embed(
            title='Додати співвласника',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.response.edit_message(embed=emb, components=[])
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Додати співвласника", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Додати співвласника", description=f"{interaction.author.mention}, Ви **не можете** додати **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(self.find['role'])
                if role in member.roles:
                    finds = clans.find_one(
                        {"guild_id": member.guild.id, "prava": 1, "room_name": self.find['room_name']})
                    if finds:
                        emb = disnake.Embed(
                            title='Додати співвласника',
                            description=f'{interaction.author.mention}, користувач {member.mention} вже є **Співвласником** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        emb = disnake.Embed(
                            title='Додати співвласника',
                            description=f'{interaction.author.mention}, ви **надали** користувачу {member.mention} **Співвласника** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        oks = []
                        for i in clans.find({"manage_id": member.id, "guild_id": interaction.guild.id}):
                            oks.append(i)
                        zx = len(oks)

                        post = {
                            "manage_id": member.id,
                            "prava": 1,
                            "channel": channel.id,
                            "role": role.id,
                            "guild_id": interaction.guild.id,
                            "counte": zx + 1,
                            "room_name": self.find['room_name']
                        }
                        clans.insert_one(post)
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Додати співвласника',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            msg = await interaction.response.edit_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Видалити співвласника", style=ButtonStyle.gray, row=2)
    async def bu1222(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        emb = disnake.Embed(
            title='Видалити співвласника',
            description=f'{interaction.author.mention}, **згадайте** користувача.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            num1 = self.find
            self.l_room = clans
            id_mem = res.content \
                .replace("<", "") \
                .replace("@", "") \
                .replace("!", "") \
                .replace(">", "")
            try:
                member = await interaction.guild.fetch_member(int(id_mem))
            except:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                raise
            if member:
                if member.bot:
                    embed = disnake.Embed(
                        title="Видалити співвласника", description=f"{interaction.author.mention}, Ви **не можете** провести **цю** операцію з **ботом...** ", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                if member == interaction.author:
                    embed = disnake.Embed(
                        title="Видалити співвласника", description=f"{interaction.author.mention}, Ви **не можете** видалити **самого себе**.", color=0x2f3136)
                    embed.set_thumbnail(url=interaction.author.display_avatar)
                    return await interaction.edit_original_message(embed=embed, view=clan_button_back(self.find, self.bot, self.member))
                role = interaction.guild.get_role(num1['role'])
                if role in member.roles:
                    finds = self.l_room.find_one(
                        {"manage_id": member.id, "guild_id": interaction.guild.id, "prava": 1})
                    if not finds:
                        emb = disnake.Embed(
                            title='Видалити співвласника',
                            description=f'{interaction.author.mention}, користувач {member.mention} **не** є **Співвласником** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                    else:
                        emb = disnake.Embed(
                            title='Видалити співвласника',
                            description=f'{interaction.author.mention}, ви **видалили** з користувача {member.mention} **Співвласника** в клані <#{channel.id}>', color=0x2f3136
                        )
                        emb.set_thumbnail(
                            url=interaction.author.display_avatar)
                        await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
                        self.l_room.delete_one(finds)
                else:
                    emb = disnake.Embed(
                        title='Видалити співвласника',
                        description=f'{interaction.author.mention}, **Не** знаходиться в **клані.**', color=0x2f3136
                    )
                    emb.set_thumbnail(url=interaction.author.display_avatar)
                    await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
            else:
                emb = disnake.Embed(
                    title='Помилка!',
                    description=f'{interaction.author.mention}, я **не можу** знайти цього користувача! Спробуйте ще раз.', color=0x2f3136
                )
                emb.set_thumbnail(url=interaction.author.display_avatar)
                await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Видалити співвласника',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Змінити назву", style=ButtonStyle.gray, row=2)
    async def bu1222zx(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        channel = interaction.guild.get_channel(int(self.find['channel']))
        num1 = self.find
        self.l_room = clans
        emb = disnake.Embed(
            title='Змінити назву клану',
            description=f'{interaction.author.mention}, **введіть** нову назву.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            name = res.content
            await channel.edit(name=f'{name}')
            self.l_room.update_one({"room_name": num1['room_name']}, {
                                   "$set": {"room_name": name}})
            emb5 = disnake.Embed(
                title='Змінити назву клану',
                description=f'{interaction.author.mention}, **Ви** успішно **змінили** назву клану на: **{name}**.', color=0x2f3136
            )
            emb5.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb5, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Змінити назву клану',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Змінити колір", style=ButtonStyle.gray, row=2)
    async def bu1222zxzxhj(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return

        channel = interaction.guild.get_channel(int(self.find['channel']))
        num1 = self.find
        self.l_room = clans
        emb = disnake.Embed(
            title='Змінити колір',
            description=f'{interaction.author.mention}, **введіть** новий колір.', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)

        msg = await interaction.response.edit_message(embed=emb, view=None)
        try:
            res = await self.bot.wait_for("message", check=lambda i: i.author == interaction.author, timeout=60)
            await res.delete()
            col = res.content
            colors = col\
                .replace("#", "")
            role = interaction.guild.get_role(num1['role'])
            color = int(f"{colors}", 16)
            await role.edit(color=disnake.Color(color))
            emb = disnake.Embed(
                title='Змінити колір',
                description=f'{interaction.author.mention}, **Ви** успішно **змінили** колір **клану** на **{col}**.', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))
        except asyncio.TimeoutError:
            emb = disnake.Embed(
                title='Зміна Кольору Ролі',
                description=f'{interaction.author.mention}, час **вийшов**!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await msg.edit(embed=emb, view=clan_button_back(self.find, self.bot, self.member))

    @disnake.ui.button(label="Закрити", style=ButtonStyle.red, row=3)
    async def bu1222zxzx(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        if interaction.author != self.member:
            pass
            return
        await interaction.delete_original_message()


class Dropdown(disnake.ui.Select):
    def __init__(self, interaction, finds, bot, member: disnake.Member):
        self.interaction = interaction
        self.finds = finds
        self.client = pymongo.MongoClient(
            "mongodb+srv://test:test@kolund.c04hlak.mongodb.net/?retryWrites=true&w=majority")
        self.l_room = self.client.lan.clans
        self.g_count = self.client.lan.guild_count
        self.bot = bot
        self.member = member
        optioons = []
        names = []
        for index, r in enumerate(self.finds):
            if r['prava'] == 2:
                own = 'Власник'
            elif r['prava'] == 1:
                own = 'Співвласник'
            names.append({"name": r['room_name']})
            optioons.append(disnake.SelectOption(
                label=r['room_name'], value=f"select_l_room_1", description=f"Ви: {own} цього клану"))
        super().__init__(
            options=optioons,
            placeholder="Виберіть клан!",
            min_values=1,
            max_values=1,
        )

    async def callback(self, interaction: disnake.MessageInteraction):
        names = []
        for index, r in enumerate(self.finds):
            if r['prava'] == 2:
                own = 'Власник'
            elif r['prava'] == 1:
                own = 'Співвласник'
            names.append({"name": r['room_name']})
        if self.values[0] == 'select_l_room_1':
            abc = names[0]
        if self.values[0] == 'select_l_room_2':
            abc = names[1]
        elif self.values[0] == 'select_l_room_3':
            abc = names[2]
        elif self.values[0] == 'select_l_room_4':
            abc = names[3]
        elif self.values[0] == 'select_l_room_5':
            abc = names[4]
        elif self.values[0] == 'select_l_room_6':
            abc = names[5]
        elif self.values[0] == 'select_l_room_7':
            abc = names[6]
        elif self.values[0] == 'select_l_room_8':
            abc = names[7]
        elif self.values[0] == 'select_l_room_9':
            abc = names[8]
        elif self.values[0] == 'select_l_room_10':
            abc = names[9]
        if own == "Співвласник":
            num1 = clans.find_one(
                {"room_name": abc['name'], "guild_id": interaction.guild.id, "manage_id": interaction.author.id})
            print(num1['channel'])
            channel = interaction.guild.get_channel(int(num1['channel']))
        else:
            num1 = clans.find_one(
                {"room_name": abc['name'], "guild_id": interaction.guild.id, "manage_id": interaction.author.id, "romes": 0})
            print(num1['channel'])
            channel = interaction.guild.get_channel(num1['channel'])

        role = interaction.guild.get_role(num1['role'])
        if own == "Співвласник":
            emb = disnake.Embed(
                title=f'Управління Кланом — {num1["room_name"]}',
                description=f'Натисніть **будь-яку** кнопку.', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            msg = await interaction.response.edit_message(embed=emb, view=clan_button2(num1, self.bot, self.member))
        else:
            emb2 = disnake.Embed(
                title=f'Управління Кланом — {num1["room_name"]}',
                description=f'Дата створення: <t:{num1["time_create"]}:F>\nСлоти: **{len(role.members)} / 30**\nСтворювач: <@{num1["owner_id"]}>\nРоль: <@&{num1["role"]}>', color=0x2f3136
            )
            emb2.set_thumbnail(url=interaction.author.display_avatar)
            msg = await interaction.response.edit_message(embed=emb2, view=clan_button(num1, self.bot, self.member))


class DropdownView(disnake.ui.View):
    def __init__(self, interaction, finds, bot, member: disnake.Member):
        super().__init__()
        self.interaction = interaction
        self.finds = finds
        self.bot = bot
        self.member = member
        self.add_item(Dropdown(self.interaction,
                      self.finds, self.bot, self.member))


@tasks.loop(seconds=60)
async def clanvoice():
    for guild in bot.guilds:
        if guild.id == 930455019038326885:
            for channel in guild.voice_channels:
                for member in channel.members:
                    if member.voice.channel.category.id == 930455019776516138:
                        clans.update_one({"channel": member.voice.channel.id}, {"$inc": {"online": 60}})

@bot.event
async def on_ready():
    print("connect")
    clanvoice.start()


@bot.slash_command(name="clan")
async def clan(interaction):
    pass


@clan.sub_command(name="create", description="Створити користувачеві клан.")
@commands.has_permissions(administrator=True)
async def clan_cr(self, interaction, member: disnake.Member = commands.Param(name="користувач", description="майбутній власник клану"), color: str = commands.Param(name="колір", description="колір ролі і клану."), *, name=commands.Param(name="ім'я", description="ім'я клану")):
    await interaction.response.defer()
    okey = []
    for i in clans.find({"owner_id": member.id, "guild_id": interaction.guild.id}):
        okey.append(i)
    if len(okey) == 1:
        emb = disnake.Embed(
            title='Створити клан', description=f'{interaction.author.mention}, {member.mention} **вже** має **клан.**', color=0x2f3136)
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.edit_original_message(embed=emb)
        return

    color = color \
        .replace("#", "")
    try:
        color = int(f"{color}", 16)
    except:
        emb = disnake.Embed(
            title=f'Створення Клану',
            description=f'{interaction.user.mention}, **вкажіть** [HEX-COLOR](https://csscolor.ru/) в **колір** ролі.', color=0x2f3136)
        emb.set_thumbnail(url=interaction.user.avatar)
        await interaction.edit_original_message(embed=emb, view=None)
        raise
    category = disnake.utils.get(
        interaction.guild.categories, id=930803186640506910)
    channel2 = await interaction.guild.create_voice_channel(name=f'{name}', category=category, reason='Клани')
    role = await interaction.guild.create_role(name=name, color=disnake.Color(color))
    emb = disnake.Embed(
        title='Створення Клану',
        description=f'{interaction.author.mention}, ви **створили** клан <#{channel2.id}> з роллю {role.mention} для користувача {member.mention}', color=0x2f3136)
    emb.set_thumbnail(url=interaction.author.display_avatar)
    await interaction.edit_original_message(embed=emb)
    await member.add_roles(role)
    everyone = interaction.guild.get_role(interaction.guild.id)
    await channel2.set_permissions(role, connect=True, view_channel=True)
    await channel2.set_permissions(everyone, connect=False, view_channel=False)
    coll.update_one({"id": member.id}, {"$set": {"clan_room_id": channel2.id}})
    coll.update_one({"id": member.id}, {"$set": {"clan": name}})
    post = {
        "owner_id": member.id,
        "manage_id": member.id,
        "prava": 2,
        "channel": channel2.id,
        "role": role.id,
        "time_create": int(time.time()),
        "time_end": int(time.time()) + 2592000,
        "room_name": name,
        "counte": len(okey) + 1,
        "guild_id": interaction.guild.id,
        "online": 0,
        "romes": 0,
        "balance": 0
    }
    clans.insert_one(post)
    emb = disnake.Embed(
        title='Створити клан',
        description=f'{member.mention}, {interaction.author.mention} **створив** клан  {channel2.mention} з роллю **{role.mention}**', color=0x2f3136)
    emb.set_thumbnail(url=member.display_avatar)
    await member.send(embed=emb)


@clan.sub_command(
    name='manage',
    description=f'Управління кланом.',
    guild_ids=test_guild
)
async def room_manage(self, interaction):
    await interaction.response.defer()
    emb_load = disnake.Embed(
        title='Завантаження....',
        description=f'{interaction.author.mention}, відбувається завантаження списку кланів! **Очікуйте**!', color=0x2f3136
    )
    emb_load.set_thumbnail(url=interaction.author.display_avatar)
    msg = await interaction.edit_original_message(embed=emb_load)
    finds = []
    for i in clans.find({"manage_id": interaction.author.id, "guild_id": interaction.guild.id}):
        finds.append(i)
    if not finds:
        emb = disnake.Embed(
            title='Помилка',
            description=f'{interaction.author.mention}, у вас **немає** клану!',
            color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await msg.edit(embed=emb)
    else:
        emb2 = disnake.Embed(
            title='Управління кланом',
            description=f'{interaction.author.mention}, **виберіть** клан, з яким хочете взаємодіяти, нижче!', color=0x2f3136
        )
        emb2.set_thumbnail(url=interaction.author.display_avatar)
        optioons = []
        names = []
        for index, r in enumerate(finds):
            if r['prava'] == 2:
                own = 'Власник'
            elif r['prava'] == 1:
                own = 'Співвласник'
            names.append({"name": r['room_name']})
            optioons.append(disnake.SelectOption(
                label=r['room_name'], value=f"select_l_room_{r['counte']}", description=f"Ви: {own} цього клану"))
        await msg.edit(embed=emb2, view=DropdownView(interaction, finds, bot, interaction.author))


@clan.sub_command(
    name='leave',
    description=f'Покинути клан.',
    guild_ids=test_guild
)
async def room_managezxcv(self, interaction):
    await interaction.response.defer()
    room = int(m.find_one({"id": interaction.author.id})['clan_room_id'])
    if room == 0:
        emb2 = disnake.Embed(
            title='Покинути клан',
            description=f'{interaction.author.mention}, **У** вас **відсутній** клан.', color=0x2f3136
        )
        emb2.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.edit_original_message(embed=emb2)
        return

    clan_room = clans.find_one({"channel": room, "romes": 0})
    if clan_room['owner_id'] == interaction.author.id:
        emb2 = disnake.Embed(
            title='Покинути клан',
            description=f'{interaction.author.mention}, **Ви** не можете **покинути** свій же **клан**.', color=0x2f3136
        )
        emb2.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.edit_original_message(embed=emb2)
        return

    role = interaction.guild.get_role(clan_room['role'])
    channel = interaction.guild.get_channel(clan_room['channel'])
    emb = disnake.Embed(
        title='Покинути клан',
        description=f'{interaction.author.mention}, **Ви** успішно **покинули** клан <#{channel.id}>', color=0x2f3136
    )
    emb.set_thumbnail(url=interaction.author.display_avatar)
    member = interaction.author
    await interaction.edit_original_message(embed=emb)
    await channel.set_permissions(member, connect=False, view_channel=False)
    finds = []
    for i in clans.find({"manage_id": interaction.author.id, "guild_id": interaction.guild.id, "prava": 1}):
        clans.delete_one(i)
    coll.update_one({"id": member.id}, {"$set": {"clan_room_id": 0}})
    try:
        await member.remove_roles(role)
    except:
        pass


@clan.sub_command(
    name='edit',
    description=f'Видалити/Продовжити клан користувачеві'
)
@commands.has_permissions(administrator=True)
async def redit(self, interaction, channel: disnake.VoiceChannel = commands.Param(name="канал", description="Вкажіть канал або його ID"), status: int = commands.Param(name="тип", description="Видалити або Продовжити особисту кімнату користувачеві", choices=[disnake.OptionChoice(name="Продовжити", value=1), disnake.OptionChoice(name="Видалити", value=2)])):
    finds = clans.find_one({"channel": channel.id})
    if finds:
        if status == 1:
            emb = disnake.Embed(
                title='Продовження клану',
                description=f'{interaction.author.mention}, ви **продовжили** клан <#{channel.id}> на місяць!', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.send(embed=emb)
            clans.update_one({"channel": channel.id}, {
                             "$inc": {"time_end": 2592000}})
        elif status == 2:

            xm = clans.find_one({"channels": channel.id})

            role = interaction.guild.get_role(finds['role'])
            for member in role.members:
                coll.update_one({"id": member.id}, {
                                "$set": {"clan_room_id": 0}})
            emb = disnake.Embed(
                title='Видалення клану',
                description=f'{interaction.author.mention}, ви **видалили** клан <#{channel.id}> та її роль {role.mention}', color=0x2f3136
            )
            emb.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.send(embed=emb)
            await role.delete()
            await channel.delete()
            clans.delete_one(finds)
    else:
        emb = disnake.Embed(
            title='Помилка',
            description=f'{interaction.author.mention}, цей клан **не є особистим**!', color=0x2f3136
        )
        emb.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.send(embed=emb)


async def room_managezxcvzxzxzx(self, interaction):
    await interaction.response.defer()
    iters = 10
    # отримуємо список з рейтингом за спаданням
    rows = clans.find(limit=iters).sort("online", -1)
    count = 0
    text = ""
    em = {
        1: economy['number_one'],
        2: economy['number_two'],
        3: economy['number_free'],
        4: economy['number_four'],
        5: economy['number_five'],
        6: economy['number_six'],
        7: economy['number_seven'],
        8: economy['number_eight'],
        9: economy['number_nine'],
        10: economy['number_ten']
    }
    try:
        for place, x in enumerate(clans.find(limit=iters).sort("online", -1), start=1):
            nam = str(x["channel"])
            if nam == None:
                continue
            try:
                lvl = x["online"]
            except:
                pass
            channel = interaction.author.guild.get_channel(int(nam))
            count += 1
            text += f"{em[place]} **・ {x['room_name']}**\n**{lvl // 3600}** год. **{(lvl // 60) % 60}** хв. **{lvl % 60}** сек.\n"
            embed = disnake.Embed(
                title="ТОП-10 користувачів за онлайн в кланах.", description=f"{text}", color=0x2F3136)
            embed.set_thumbnail(url=bot.user.avatar)
        await interaction.edit_original_message(embed=embed)
    except:
        embed = disnake.Embed(
            title="ТОП-10 користувачів за онлайн в кланах.", description=f"Порожньо...", color=0x2F3136)
        embed.set_thumbnail(url=bot.user.avatar)
        await interaction.edit_original_message(embed=embed)


@clan.sub_command(
    name='members',
    description=f'Список учасників клану',
    guild_ids=test_guild
)
async def command_namez(self, interaction):
    room = int(m.find_one({"id": interaction.author.id})['clan_room_id'])
    if room == 0:
        emb2 = disnake.Embed(
            title='Профіль клану',
            description=f'{interaction.author.mention}, **У** вас **відсутній** клан.', color=0x2f3136
        )
        emb2.set_thumbnail(url=interaction.author.display_avatar)
        await interaction.edit_original_message(embed=emb2)
        return
    clan_room = clans.find_one({"channel": room, "romes": 0})
    role = interaction.guild.get_role(clan_room['role'])
    pages = []
    page_content = ""
    number = 0
    for member in role.members:
        number += 1
        if (number > 0) and (number % 15 == 0):
            pages.append(page_content)
            page_content = ""
        if member.id == clan_room['owner_id']:
            page_content += f"<:point:1053335441765564457> {member.mention} - Створювач **клану**.\n"
        else:
            page_content += f"<:point:1053335441765564457> {member.mention} - Учасник **клану**.\n"
    if (page_content != "") and not (page_content in pages):
        pages.append(page_content)
    paginator = ButtonPaginato(title=f"Всього {number} користувачів в клані {clan_room['room_name']}",
                               segments=pages, invalid_user_function=fu, suffix=interaction.author.avatar, color=0x2F3136)
    try:
        await paginator.start(interaction)
    except:
        embed = disnake.Embed(
            title=f"Всього {number} користувачів в клані {clan_room['room_name']}", description="Порожньо.", color=0x2F3136)
        embed.set_thumbnail(url=interaction.author.avatar)
        await interaction.send(embed=embed, ephemeral=True)


@clan.sub_command(
    name='profile',
    description=f'Профіль клану.',
    guild_ids=test_guild
)
async def room_managezxcvzxzx(self, interaction, member: disnake.Member = None):
    post = {
        "id": interaction.author.id,
        "online": 0,
        "pair": "Відсутня",
        "clan": "Відсутній",
        "balance": 0,
        "rooms": [],
        "clan_room_id": 0,
        "message": 0,
        "status": "Відсутній"

    }
    if coll.count_documents({"id": interaction.author.id}) == 0:
        coll.insert_one(post)
    if member is not None:
        await interaction.response.defer()
        interaction.author = member
        room = int(m.find_one({"id": interaction.author.id})['clan_room_id'])
        if room == 0:
            emb2 = disnake.Embed(
                title='Профіль клану',
                description=f'{interaction.author.mention}, **відсутній** клан.', color=0x2f3136
            )
            emb2.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb2)
            return
        clan_room = clans.find_one({"channel": room, "romes": 0})

        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(current_dir, 'assets', 'clan_pr.png')
        base = Image.open(file_path).convert('RGBA')
        woner = interaction.guild.get_member(int(clan_room['owner_id']))
        url = str(woner.display_avatar.url)
        responese = requests.get(url, stream=True)
        responese = Image.open(io.BytesIO(responese.content))
        responese = responese.convert('RGBA')
        role = interaction.guild.get_role(clan_room['role'])
        pfp = responese
        draw = ImageDraw.Draw(base)
        font = ImageFont.truetype("ofont.ru_Arial.ttf", 24)
        font2 = ImageFont.truetype("ofont.ru_Arial.ttf", 33)
        font3 = ImageFont.truetype("ofont.ru_Arial.ttf", 18)
        nl = str(woner.name)
        find = clans.find_one({"channel": room, "prava": 1})
        if not find:
            pass
        else:
            member = interaction.guild.get_member(int(find['manage_id']))
            url1 = str(member.display_avatar.url)
            responese1 = requests.get(url1, stream=True)
            responese1 = Image.open(io.BytesIO(responese1.content))
            responese1 = responese1.convert('RGBA')
            pfp1 = responese1
            role = interaction.guild.get_role(clan_room['role'])
            nl2 = str(member.name)
            pfp1 = circle(pfp1, size=(42, 41))
            base.paste(pfp1, (103, 471), pfp1)
            name2 = f"{nl2[:20]}..." if len(nl2) > 20 else f"{nl2}"
            draw.text((160, 478), f"{name2}", font=font3)
        mesto = await return_mesto(int(clan_room['owner_id']))
        name = f"{nl[:20]}..." if len(nl) > 20 else f"{nl}"
        pfp = circle(pfp, size=(54, 53))
        draw.text(
            (515, 104), f"{clan_room['online'] // 3600} год. {(clan_room['online'] // 60) % 60} хв.", font=font3)
        draw.text((118, 100), f"{str(clan_room['room_name'])}", font=font)
        draw.text((285, 230), f"{str(len(role.members))}", font=font2)
        draw.text((110, 401), f"{name}", font=font3)
        draw.text((778, 104), f"Місце в топі: {mesto}", font=font3)
        base.paste(pfp, (43, 392), pfp)
        with BytesIO() as a:
            base.save('assets/bans.png')
            file_path = os.path.join(os.getcwd(), "assets/bans.png")
            file = disnake.File(file_path, filename="bans.png")
            await interaction.edit_original_message(file=file)
    else:
        await interaction.response.defer()
        room = int(m.find_one({"id": interaction.author.id})['clan_room_id'])
        if room == 0:
            emb2 = disnake.Embed(
                title='Профіль клану',
                description=f'{interaction.author.mention}, **У** вас **відсутній** клан.', color=0x2f3136
            )
            emb2.set_thumbnail(url=interaction.author.display_avatar)
            await interaction.edit_original_message(embed=emb2)
            return
        clan_room = clans.find_one({"channel": room, "romes": 0})
        woner = interaction.guild.get_member(int(clan_room['owner_id']))
        base = Image.open("clan_pr.png").convert("RGBA")
        url = str(woner.display_avatar.url)
        responese = requests.get(url, stream=True)
        responese = Image.open(io.BytesIO(responese.content))
        responese = responese.convert('RGBA')
        role = interaction.guild.get_role(clan_room['role'])
        pfp = responese
        draw = ImageDraw.Draw(base)
        font = ImageFont.truetype("ofont.ru_Arial.ttf", 24)
        font2 = ImageFont.truetype("ofont.ru_Arial.ttf", 33)
        font3 = ImageFont.truetype("ofont.ru_Arial.ttf", 18)
        nl = str(woner.name)
        find = clans.find_one({"channel": room, "prava": 1})
        if not find:
            pass
        else:
            member = interaction.guild.get_member(int(find['manage_id']))
            url1 = str(member.display_avatar.url)
            responese1 = requests.get(url1, stream=True)
            responese1 = Image.open(io.BytesIO(responese1.content))
            responese1 = responese1.convert('RGBA')
            pfp1 = responese1
            role = interaction.guild.get_role(clan_room['role'])
            nl2 = str(member.name)
            pfp1 = circle(pfp1, size=(42, 41))
            base.paste(pfp1, (103, 471), pfp1)
            name2 = f"{nl2[:20]}..." if len(nl2) > 20 else f"{nl2}"
            draw.text((160, 478), f"{name2}", font=font3)
        mesto = await return_mesto(interaction.author.id)
        name = f"{nl[:20]}..." if len(nl) > 20 else f"{nl}"
        pfp = circle(pfp, size=(54, 53))
        draw.text(
            (515, 104), f"{clan_room['online'] // 3600} год. {(clan_room['online'] // 60) % 60} хв.", font=font3)
        draw.text((118, 100), f"{str(clan_room['room_name'])}", font=font)
        draw.text((330, 230), f"{str(len(role.members))}", font=font2)
        draw.text((110, 401), f"{name}", font=font3)
        draw.text((778, 104), f"Місце в топі: {mesto}", font=font3)
        base.paste(pfp, (47, 393), pfp)
        with BytesIO() as a:
            base.save('assets/bans.png')
            file_path = os.path.join(os.getcwd(), "assets/bans.png")
            file = disnake.File(file_path, filename="bans.png")
            await interaction.edit_original_message(file=file)


bot.run("")