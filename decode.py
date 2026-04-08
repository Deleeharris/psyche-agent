import os
import scry
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

GRIMOIRE_DIR = "./grimoire"

async def cast_spell(spell_name, user_request):

    spell_path = os.path.join(GRIMOIRE_DIR, f"{spell_name}.md")
    
    if not os.path.exists(spell_path):
        return f"🔮 *Psyche searches her shelves...* I don't have a '{spell_name}' spell yet, bestie!"

    with open(spell_path, 'r') as f:
        instructions = f.read()

    prompt = f"""
    Translate these Markdown instructions into a Python script.
    
    SPELL INSTRUCTIONS:
    {instructions}
    
    USER INPUT:
    {user_request}
    
    RULES:
    1. Output ONLY valid Python code. No backticks, no markdown.
    2. Assume 'os', 'sqlite3', and 'datetime' are available.
    3. The 'scry' module is available. Use 'await scry.research(query)' or 'await scry.lookup(query)' for internet tasks.
    4. The final output must be stored in a variable named 'spell_result'.
    """

    response = await client.chat.completions.create(
        model="arcee-ai/trinity-large-preview:free",
        messages=[{"role": "system", "content": prompt}]
    )

    generated_code = response.choices[0].message.content.replace("```python", "").replace("```", "").strip()

    local_vars = {}
    try:
        exec(generated_code, globals(), local_vars)
        return local_vars.get("spell_result", "The spell finished, but left no message in the crystal ball. ✨")
    except Exception as e:
        return f"⚠️ The spell fizzled! Error: {str(e)}"