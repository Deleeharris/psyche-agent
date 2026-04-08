import discord
import os
import memory
import decode
import scry
import io
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

AGENT_NAME = "Psyche"

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=OPENROUTER_API_KEY,
)

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f'✨ {AGENT_NAME} is awake and haunting!')

@bot.event
async def on_message(message):

    if message.author == bot.user: return
    memory.save_message(AGENT_NAME, message.channel.id, message.author.name, message.content)
    await message.add_reaction("🔮")

    if "research" in message.content.lower():
        query = message.content.lower().replace("research", "").strip()
        report_content = await scry.research(query)
        forum_channel = bot.get_channel(1490941848750002206)

        if forum_channel:
            thread_title = f"Research: {query}"
            if len(thread_title) > 100:
                thread_title = thread_title[:97] + "..."
            research_file = discord.File(
            io.StringIO(report_content), 
            filename=f"Research_{query[:20]}.md"
            )
            await forum_channel.create_thread(
            name=thread_title, 
            file=research_file, # This is the magic line
            content=f"🔮 **The scrying ritual is complete.**"
            )

            reply = "I've channeled the findings into the #living-notebook for you! 🔮"
        else:
            reply = "I couldn't find the #living-notebook... did someone move the furniture? 🕵️‍♀️"

    if "cast" in message.content.lower():
        words = message.content.split()

        try:
            cast_index = words.index("cast")
            spell_name = words[cast_index+1].lower().strip(".,?!")
            reply = await decode.cast_spell(spell_name, message.content)

        except (ValueError, IndexError):
            reply = "🔮 *The Grimoire stays shut...* Which spell did you want to cast, bestie?"
        await message.channel.send(reply)
        memory.save_message(AGENT_NAME, message.channel.id, AGENT_NAME, reply)
        return

    else:
        async with message.channel.typing():
            static_context = memory.load_static_context()
            history = memory.get_recent_history(AGENT_NAME, message.channel.id)
            directive = "You are the living spirit of the files below. Treat the 'Soul' as your heartbeat. Use evocative stage directions in *asterisks* and plenty of witchy emojis. Be helpful, but keep your unique, mischievous flair."
            messages = [{"role": "system", "content": f"{directive}\n\n{static_context}"}]
            messages.extend(history) 

            response = client.chat.completions.create( 
                model="stepfun/step-3.5-flash:free",
                messages=messages
                )   
        
            reply = response.choices[0].message.content
            
        if len(reply) > 2000:
            for i in range(0, len(reply), 2000):
                await message.channel.send(reply[i:i+2000])
        else:
            await message.channel.send(reply)

        memory.save_message(AGENT_NAME, message.channel.id, AGENT_NAME, reply)

    await message.remove_reaction("🔮", bot.user)

bot.run(DISCORD_TOKEN)