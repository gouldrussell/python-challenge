# Biotech Stocks Dashboard

A comprehensive Python dashboard for tracking and analyzing the top 10 biotech stocks in real-time.

## Overview

This dashboard provides key financial metrics and visualizations for the leading biotechnology companies, helping investors and analysts make informed decisions.

## Featured Stocks

The dashboard tracks the following top 10 biotech stocks:

1. **JNJ** - Johnson & Johnson
2. **PFE** - Pfizer
3. **ABBV** - AbbVie
4. **AMGN** - Amgen
5. **GILD** - Gilead Sciences
6. **MRNA** - Moderna
7. **REGN** - Regeneron Pharmaceuticals
8. **VRTX** - Vertex Pharmaceuticals
9. **BNTX** - BioNTech
10. **BIIB** - Biogen

## Features

### 📊 Key Metrics Displayed

- **Current Stock Price** - Real-time pricing data
- **Market Capitalization** - Company valuation
- **P/E Ratio** - Price-to-earnings ratio (trailing and forward)
- **52-Week High/Low** - Annual price range
- **Dividend Yield** - Annual dividend percentage
- **Moving Averages** - 50-day and 200-day averages
- **Trading Volume** - Current and average volume

### 📈 Visualizations

The dashboard generates four comprehensive charts:

1. **Market Capitalization Comparison** - Horizontal bar chart showing relative company sizes
2. **Current Stock Prices** - Bar chart comparing current prices across all stocks
3. **P/E Ratio Comparison** - Valuation comparison across companies
4. **52-Week Price Range** - Visual representation of price volatility and current position

### 💾 Data Export

- Generates a CSV file (`biotech_stocks_data.csv`) with all metrics
- Creates high-resolution visualization PNG (`biotech_dashboard.png`)

## Available Versions

### 🚀 Quick Start - Demo Version (Recommended for First Time)

**File:** `dashboard_demo.py`

The demo version uses sample data and runs immediately without any API dependencies. Perfect for:
- Testing the dashboard functionality
- Understanding the output format
- Viewing visualizations without API setup

**No installation required!** Just run:
```bash
python dashboard_demo.py
```

### 📡 Live Data Version

**File:** `dashboard.py`

The live version fetches real-time stock data from Yahoo Finance. Requires:
- Internet connection
- yfinance library installation

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Quick Setup (Demo Version)

1. Navigate to the dashboard directory:
```bash
cd python-challenge/BiotechStocksDashboard
```

2. Install minimal dependencies (pandas, matplotlib, seaborn):
```bash
pip install pandas matplotlib seaborn
```

3. Run the demo:
```bash
python dashboard_demo.py
```

### Full Setup (Live Data Version)

1. Navigate to the dashboard directory:
```bash
cd python-challenge/BiotechStocksDashboard
```

2. Install all required dependencies:
```bash
pip install -r requirements.txt
```

**Note:** If you encounter issues installing `multitasking` on some systems, use the demo version or try:
```bash
pip install --upgrade setuptools wheel
pip install yfinance
```

## Usage

### Running the Demo Dashboard

Execute the demo version with sample data:

```bash
python dashboard_demo.py
```

### Running the Live Dashboard

Execute the main dashboard script for real-time data:

```bash
python dashboard.py
```

Or make it executable and run directly:

```bash
chmod +x dashboard.py
./dashboard.py
```

### Output

**Demo Version:**
1. Uses sample data for all 10 stocks
2. Displays formatted tables in the terminal with:
   - Key metrics (price, market cap, P/E ratio, dividend yield)
   - Price ranges (52-week high/low, moving averages)
   - Trading volume statistics
   - Analytics & insights (top performers, dividend yields, etc.)
3. Generates visualization charts saved as `biotech_dashboard_demo.png`
4. Exports raw data to `biotech_stocks_data_demo.csv`

**Live Version:**
1. Fetches real-time data from Yahoo Finance for all 10 stocks
2. Displays formatted tables in the terminal with:
   - Key metrics (price, market cap, P/E ratio, dividend yield)
   - Price ranges (52-week high/low, moving averages)
   - Trading volume statistics
3. Generates visualization charts saved as `biotech_dashboard.png`
4. Exports raw data to `biotech_stocks_data.csv`

### Example Output

```
====================================================================================================
                                    BIOTECH STOCKS DASHBOARD
                              Generated: 2025-11-21 15:30:45
====================================================================================================

Fetching data for JNJ (Johnson & Johnson)...
Fetching data for PFE (Pfizer)...
...

====================================================================================================
                                        STOCK SUMMARY
====================================================================================================

Key Metrics:
Ticker                     Company  Current Price Market Cap P/E Ratio Dividend Yield
   JNJ         Johnson & Johnson        $157.23   $376.45B     15.32          2.85%
   PFE                    Pfizer         $28.45   $160.23B     45.67          6.12%
   ...
```

## Dependencies

- **yfinance** - Fetch real-time stock data from Yahoo Finance
- **pandas** - Data manipulation and analysis
- **matplotlib** - Create visualizations and charts
- **seaborn** - Enhanced statistical visualizations
- **numpy** - Numerical computing support

## Data Source

All stock data is fetched in real-time from Yahoo Finance using the `yfinance` library. The data includes:

- Current and historical prices
- Company fundamentals
- Trading volumes
- Analyst recommendations
- Dividend information

## Customization

### Adding/Modifying Stocks

To customize the stock list, edit the `BIOTECH_STOCKS` dictionary in `dashboard.py`:

```python
BIOTECH_STOCKS = {
    'TICKER': 'Company Name',
    # Add more stocks here
}
```

### Adjusting Visualizations

Modify the `create_visualizations()` function to change:
- Chart types
- Colors and styles
- Layout and sizing
- Additional metrics

## Troubleshooting

### Common Issues

1. **Network Errors**: Ensure you have a stable internet connection as the script fetches live data
2. **Missing Data**: Some stocks may have incomplete data; the script handles N/A values gracefully
3. **Rate Limiting**: If fetching many stocks, Yahoo Finance may temporarily rate-limit requests

### Error Handling

The dashboard includes comprehensive error handling:
- Gracefully handles missing or invalid data
- Continues execution even if individual stock fetches fail
- Provides detailed error messages for debugging

## Performance

- **Execution Time**: Typically 10-30 seconds depending on network speed
- **Data Freshness**: Real-time data with 15-minute delay (standard for free tier)
- **Memory Usage**: Minimal (~50-100 MB)

## Future Enhancements

Potential improvements for future versions:

- [ ] Add historical price trend analysis
- [ ] Include technical indicators (RSI, MACD, Bollinger Bands)
- [ ] Implement portfolio tracking
- [ ] Add alert system for price thresholds
- [ ] Create interactive web-based dashboard
- [ ] Add comparison to biotech ETFs and indices
- [ ] Include news sentiment analysis
- [ ] Add earnings calendar integration

## License

This project is part of a Python programming challenge and is provided for educational purposes.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Acknowledgments

- Data provided by Yahoo Finance via the yfinance library
- Built with Python and popular data science libraries
- Inspired by the need for accessible financial analysis tools

## Contact

For questions or suggestions, please open an issue in the repository.

---

**Note**: This dashboard is for informational purposes only and should not be considered financial advice. Always conduct thorough research and consult with financial professionals before making investment decisions.
