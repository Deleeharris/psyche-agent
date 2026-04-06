import discord
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Pull the keys from the environment
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# LOAD PSYCHE'S MEMORY
def load_context():
    with open('SOUL.md', 'r') as f: soul = f.read()
    with open('IDENTITY.md', 'r') as f: identity = f.read()
    with open('USER.md', 'r') as f: user = f.read()
    return f"{identity}\n\n{soul}\n\n{user}"

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=OPENROUTER_API_KEY,
)

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f'✨ Psyche is awake and haunting {bot.user}!')

@bot.event
async def on_message(message):
    if message.author == bot.user: return
    if not isinstance(message.channel, discord.DMChannel): return # Only DMs for now

    async with message.channel.typing():
        context = load_context()
        response = client.chat.completions.create(
          model="arcee-ai/trinity-large-preview:free",
          messages=[
            {"role": "system", "content": context},
            {"role": "user", "content": message.content}
          ]
        )
        await message.channel.send(response.choices[0].message.content)

bot.run(DISCORD_TOKEN)