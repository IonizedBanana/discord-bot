import discord
from mcrcon import MCRcon


with open('rcon.txt', 'r') as file:
    rcon_info = file.read().splitlines()
    rcon_ip = rcon_info[0]
    rcon_pw = rcon_info[1]


def whitelist(name):
    with MCRcon(rcon_ip, rcon_pw) as mcr:
        response = mcr.command(f"/whitelist add {name}")
        return response


class MyClient(discord.Client):
    async def on_ready(self):
        print(f'logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == client.user:
            return
        if message.content.startswith('!whitelist'):
            content = message.content.split()
            response = whitelist(content[1])
            await message.channel.send(response)


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
with open('token.txt', 'r') as file:
    token = file.read()
client.run(token)
