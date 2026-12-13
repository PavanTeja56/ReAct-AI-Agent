
import os
from serpapi import GoogleSearch
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SERPAPI_API_KEY")


def search_web(query: str) -> str:
    """Search the web and return relevant results."""

    if not API_KEY:
        return "Error: SerpAPI key is missing."

    try:
        params = {
            "engine": "google",
            "q": query,
            "api_key": API_KEY,
            "num": 5
        }

        search = GoogleSearch(params)
        results = search.get_dict()

        if "error" in results:
            return f"Search error: {results['error']}"

        organic_results = results.get("organic_results", [])

        if not organic_results:
            return "No search results found."

        output = []

        for item in organic_results[:5]:
            title = item.get("title", "No title")
            link = item.get("link", "No link")
            snippet = item.get("snippet", "No description")

            output.append(
                f"Title: {title}\n"
                f"Link: {link}\n"
                f"Description: {snippet}"
            )

        return "\n\n".join(output)

    except Exception as e:
        return f"Search failed: {str(e)}"


if __name__ == "__main__":
    print(search_web("Paradise movie review"))
