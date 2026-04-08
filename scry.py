from ddgs import DDGS

async def research(query):
    """
    Deep search for the #living-notebook.
    """
    try:
        results = DDGS().text(query, max_results=5)
        
        if not results:
            return "The scrying mirror is dark... I found no results for that query. 🔮"

        report = f"## 📚 Research Report: {query}\n\n"
        for r in results:
            report += f"### {r['title']}\n"
            report += f"**Source:** {r['href']}\n"
            report += f"{r['body']}\n\n"
        
        return report
    except Exception as e:
        return f"⚠️ My scrying ritual was interrupted! Error: {str(e)}"

async def lookup(query):
    """
    Fast, informal lookup for quick answers.
    """
    try:
        results = DDGS().text(query, max_results=3)
        if results:
            quick_facts = "\n".join([f"- {r['body']}" for r in results])
            return f"Here is what I gathered from the ether:\n\n{quick_facts}"
        return "I searched the winds, but found nothing immediate. 🌬️"
    except:
        return "The connection to the great library fizzled. Try again later, bestie!"