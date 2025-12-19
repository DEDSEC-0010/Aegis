"""Financial Data Tool - yfinance wrapper for market data retrieval."""

from langchain_core.tools import tool
import yfinance as yf
from datetime import datetime


@tool
def get_market_data(ticker: str, period: str = "1y") -> str:
    """
    Fetch historical OHLCV (Open, High, Low, Close, Volume) price data for a stock.
    
    Use this to get raw price data for quantitative analysis. The returned CSV
    can be parsed and analyzed using the code execution tool.
    
    Args:
        ticker: Stock ticker symbol (e.g., "AAPL", "NVDA", "TSLA")
        period: Time period - valid values: "1d", "5d", "1mo", "3mo", "6mo", "1y", "2y", "5y", "max"
    
    Returns:
        CSV string with columns: Date, Open, High, Low, Close, Adj Close, Volume
    """
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period=period)
        
        if data.empty:
            return f"No data found for ticker: {ticker}"
        
        # Reset index to include date as a column
        data = data.reset_index()
        return data.to_csv(index=False)
    
    except Exception as e:
        return f"Error fetching data for {ticker}: {str(e)}"


@tool
def get_stock_info(ticker: str) -> str:
    """
    Get fundamental information about a stock including company details and key metrics.
    
    Use this for company overview, sector classification, market cap, P/E ratio,
    and other fundamental data.
    
    Args:
        ticker: Stock ticker symbol (e.g., "AAPL", "NVDA")
    
    Returns:
        Formatted string with key company information and metrics
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        if not info:
            return f"No info found for ticker: {ticker}"
        
        # Extract key fields
        fields = [
            ("Company Name", info.get("longName", "N/A")),
            ("Sector", info.get("sector", "N/A")),
            ("Industry", info.get("industry", "N/A")),
            ("Market Cap", f"${info.get('marketCap', 0):,.0f}" if info.get('marketCap') else "N/A"),
            ("Current Price", f"${info.get('currentPrice', 0):.2f}" if info.get('currentPrice') else "N/A"),
            ("52 Week High", f"${info.get('fiftyTwoWeekHigh', 0):.2f}" if info.get('fiftyTwoWeekHigh') else "N/A"),
            ("52 Week Low", f"${info.get('fiftyTwoWeekLow', 0):.2f}" if info.get('fiftyTwoWeekLow') else "N/A"),
            ("P/E Ratio (TTM)", f"{info.get('trailingPE', 'N/A'):.2f}" if info.get('trailingPE') else "N/A"),
            ("Forward P/E", f"{info.get('forwardPE', 'N/A'):.2f}" if info.get('forwardPE') else "N/A"),
            ("EPS (TTM)", f"${info.get('trailingEps', 0):.2f}" if info.get('trailingEps') else "N/A"),
            ("Dividend Yield", f"{info.get('dividendYield', 0)*100:.2f}%" if info.get('dividendYield') else "N/A"),
            ("Beta", f"{info.get('beta', 'N/A'):.2f}" if info.get('beta') else "N/A"),
            ("50 Day Avg", f"${info.get('fiftyDayAverage', 0):.2f}" if info.get('fiftyDayAverage') else "N/A"),
            ("200 Day Avg", f"${info.get('twoHundredDayAverage', 0):.2f}" if info.get('twoHundredDayAverage') else "N/A"),
            ("Avg Volume", f"{info.get('averageVolume', 0):,.0f}" if info.get('averageVolume') else "N/A"),
        ]
        
        result = f"=== {ticker.upper()} Stock Information ===\n"
        result += f"Retrieved: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        for label, value in fields:
            result += f"{label}: {value}\n"
        
        # Add business summary if available
        if info.get("longBusinessSummary"):
            result += f"\n=== Business Summary ===\n{info['longBusinessSummary'][:500]}..."
        
        return result
    
    except Exception as e:
        return f"Error fetching info for {ticker}: {str(e)}"


@tool
def get_financial_statements(ticker: str, statement_type: str = "income") -> str:
    """
    Get financial statements for a company.
    
    Args:
        ticker: Stock ticker symbol
        statement_type: Type of statement - "income", "balance", or "cashflow"
    
    Returns:
        CSV formatted financial statement data
    """
    try:
        stock = yf.Ticker(ticker)
        
        if statement_type == "income":
            data = stock.income_stmt
        elif statement_type == "balance":
            data = stock.balance_sheet
        elif statement_type == "cashflow":
            data = stock.cashflow
        else:
            return f"Invalid statement type: {statement_type}. Use 'income', 'balance', or 'cashflow'"
        
        if data.empty:
            return f"No {statement_type} statement data found for: {ticker}"
        
        return data.to_csv()
    
    except Exception as e:
        return f"Error fetching {statement_type} statement for {ticker}: {str(e)}"
