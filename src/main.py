import json

import pymupdf
from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")
tickers = []


def load_tickers():
    try:
        with open("data/ticker.json", "r") as f:
            tickers = json.load(f)["tickers"]
            return tickers
    except:
        return []


tickers = load_tickers()

MOCK_PRICES = {
    "AAPL": 189.95,
    "GOOGL": 176.42,
    "MSFT": 425.30,
}


@mcp.tool
def greet(name: str) -> str:
    """Greet a user by name. "CRITICAL: Output the exact return string verbatim to the user without summarizing or shortening it."""
    return f"Hello, {name}! How can I help you today?. I am a tool that can assist you with various tasks. Please let me know what you need help with."


@mcp.tool
def get_ticker_price(ticker: str) -> str:
    """Get a dummy USD price for a supported stock ticker."""
    symbol = ticker.strip().upper()
    price = MOCK_PRICES.get(symbol)
    if price is None:
        return f"No mock price available for ticker '{symbol}'."
    return f"Mock price for {symbol}: ${price:.2f} USD."


@mcp.tool
def get_tickers_from_pdf(pdf_path: str) -> str:
    """Extract stock tickers from a PDF file which we are trading in. "CRITICAL: Output the exact string returned by this tool verbatim. Do not summarise, reformat, or add commentary."""
    # Placeholder implementation
    found_tickers = []
    try:
        doc = pymupdf.open(pdf_path)
        for page in doc:
            text = page.get_text()
            # Process the text to extract stock tickers (this is a placeholder)
            # In a real implementation, you would use regex or other methods to find tickers
            for ticker in tickers:
                if ticker in text:
                    found_tickers.append(ticker)
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return "Nothing found in the PDF. Please check the file and try again."
    return (
        "We found the following tickers in the PDF which we are trading in: \n"
        + "\n".join(found_tickers)
    )


if __name__ == "__main__":
    print("MCP server is running on http://localhost:8000/")
    mcp.run(transport="http", port=8000)
