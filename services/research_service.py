from tavily import TavilyClient
from config.settings import TAVILY_API_KEY


def research_company(company: str, website: str) -> str:
    client = TavilyClient(api_key=TAVILY_API_KEY)

    domain = website.replace("https://", "").replace("http://", "").rstrip("/")
    query = f"{company} {domain} company products services industry"

    response = client.search(query=query, max_results=5, search_depth="advanced")

    results = response.get("results", [])
    if not results:
        return f"No research results found for {company}."

    context_parts = []
    for r in results:
        title = r.get("title", "")
        content = r.get("content", "")
        url = r.get("url", "")
        context_parts.append(f"### {title}\nSource: {url}\n{content}")

    print("\n\n".join(context_parts))
    return "\n\n".join(context_parts)
