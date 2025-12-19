"""Web Search Tool - DuckDuckGo integration for grounded research."""

from langchain_core.tools import tool
from duckduckgo_search import DDGS


@tool
def search_web(query: str, max_results: int = 10) -> str:
    """
    Search the web using DuckDuckGo and return relevant results.
    
    Use this tool to find current information about companies, markets,
    news, regulations, and any factual data that may not be in your training.
    
    Args:
        query: The search query to execute
        max_results: Maximum number of results to return (default 10)
    
    Returns:
        A formatted string containing search results with titles, URLs, and snippets
    """
    try:
        ddgs = DDGS()
        results = list(ddgs.text(query, max_results=max_results))
        
        if not results:
            return f"No results found for: {query}"
        
        formatted_results = []
        for i, result in enumerate(results, 1):
            formatted_results.append(
                f"[{i}] {result.get('title', 'No title')}\n"
                f"    URL: {result.get('href', 'No URL')}\n"
                f"    {result.get('body', 'No description')}\n"
            )
        
        return "\n".join(formatted_results)
    
    except Exception as e:
        return f"Search error: {str(e)}"


@tool
def search_news(query: str, max_results: int = 10) -> str:
    """
    Search for recent news articles using DuckDuckGo News.
    
    Use this for finding recent news, press releases, and current events
    related to companies or market conditions.
    
    Args:
        query: The news search query
        max_results: Maximum number of news articles to return
    
    Returns:
        Formatted news results with titles, dates, sources, and URLs
    """
    try:
        ddgs = DDGS()
        results = list(ddgs.news(query, max_results=max_results))
        
        if not results:
            return f"No news found for: {query}"
        
        formatted_results = []
        for i, result in enumerate(results, 1):
            formatted_results.append(
                f"[{i}] {result.get('title', 'No title')}\n"
                f"    Source: {result.get('source', 'Unknown')} | Date: {result.get('date', 'Unknown')}\n"
                f"    URL: {result.get('url', 'No URL')}\n"
                f"    {result.get('body', 'No description')}\n"
            )
        
        return "\n".join(formatted_results)
    
    except Exception as e:
        return f"News search error: {str(e)}"
