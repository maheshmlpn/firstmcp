from main import get_ticker_price, get_tickers_from_pdf, greet, load_tickers


def test_greet_returns_message():
    result = greet("Alice")
    assert (
        result
        == "Hello, Alice! How can I help you today?. I am a tool that can assist you with various tasks. Please let me know what you need help with."
    )


def test_load_tickers():
    result = load_tickers()
    assert result == ["AAPL", "GOOGL", "MSFT"]


def test_get_ticker_price_is_case_insensitive():
    assert get_ticker_price(" aapl ") == "Mock price for AAPL: $189.95 USD."


def test_get_ticker_price_reports_unsupported_ticker():
    assert (
        get_ticker_price("TSLA")
        == "No mock price available for ticker 'TSLA'."
    )


def test_get_tickers_from_pdf():
    result = get_tickers_from_pdf("data/SampleData.pdf")
    print(f"Extracted tickers from PDF: {'\n'.join(result)}")
    assert (
        result
        == "We found the following tickers in the PDF which we are trading in: \nGOOGL"
    )
