import webbrowser
import urllib.parse

def search_google(query):
    query = query.strip()
    if not query:
        return "What should I search for?"
    webbrowser.open("https://www.google.com/search?q=" + urllib.parse.quote(query))
    return f"Searching Google for {query}."
