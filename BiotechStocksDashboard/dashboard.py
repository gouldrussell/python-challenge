#!/usr/bin/env python3
"""
Biotech Stocks Dashboard
A comprehensive dashboard displaying key metrics for the top 10 biotech stocks
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

# Configure plotting style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Top 10 Biotech Stocks by Market Cap
BIOTECH_STOCKS = {
    'JNJ': 'Johnson & Johnson',
    'PFE': 'Pfizer',
    'ABBV': 'AbbVie',
    'AMGN': 'Amgen',
    'GILD': 'Gilead Sciences',
    'MRNA': 'Moderna',
    'REGN': 'Regeneron Pharmaceuticals',
    'VRTX': 'Vertex Pharmaceuticals',
    'BNTX': 'BioNTech',
    'BIIB': 'Biogen'
}


def fetch_stock_data(ticker):
    """
    Fetch stock data for a given ticker symbol

    Args:
        ticker (str): Stock ticker symbol

    Returns:
        dict: Dictionary containing stock metrics
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        # Extract key metrics
        data = {
            'Ticker': ticker,
            'Company': info.get('longName', 'N/A'),
            'Current Price': info.get('currentPrice', info.get('regularMarketPrice', 'N/A')),
            'Market Cap': info.get('marketCap', 'N/A'),
            'P/E Ratio': info.get('trailingPE', 'N/A'),
            'Forward P/E': info.get('forwardPE', 'N/A'),
            '52 Week High': info.get('fiftyTwoWeekHigh', 'N/A'),
            '52 Week Low': info.get('fiftyTwoWeekLow', 'N/A'),
            'Dividend Yield': info.get('dividendYield', 'N/A'),
            '50 Day Avg': info.get('fiftyDayAverage', 'N/A'),
            '200 Day Avg': info.get('twoHundredDayAverage', 'N/A'),
            'Volume': info.get('volume', 'N/A'),
            'Avg Volume': info.get('averageVolume', 'N/A')
        }

        return data
    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")
        return None


def format_large_number(num):
    """
    Format large numbers for better readability

    Args:
        num: Number to format

    Returns:
        str: Formatted number string
    """
    if num == 'N/A' or num is None:
        return 'N/A'

    if num >= 1_000_000_000_000:  # Trillion
        return f"${num/1_000_000_000_000:.2f}T"
    elif num >= 1_000_000_000:  # Billion
        return f"${num/1_000_000_000:.2f}B"
    elif num >= 1_000_000:  # Million
        return f"${num/1_000_000:.2f}M"
    else:
        return f"${num:,.2f}"


def format_percentage(num):
    """
    Format decimal as percentage

    Args:
        num: Decimal number

    Returns:
        str: Formatted percentage string
    """
    if num == 'N/A' or num is None:
        return 'N/A'
    return f"{num*100:.2f}%"


def create_dashboard():
    """
    Create and display the biotech stocks dashboard
    """
    print("=" * 100)
    print("BIOTECH STOCKS DASHBOARD".center(100))
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}".center(100))
    print("=" * 100)
    print()

    # Fetch data for all stocks
    stocks_data = []
    for ticker, company_name in BIOTECH_STOCKS.items():
        print(f"Fetching data for {ticker} ({company_name})...")
        data = fetch_stock_data(ticker)
        if data:
            stocks_data.append(data)

    # Create DataFrame
    df = pd.DataFrame(stocks_data)

    # Display summary table
    print("\n" + "=" * 100)
    print("STOCK SUMMARY".center(100))
    print("=" * 100)

    # Create a formatted display DataFrame
    display_df = df.copy()

    # Format Market Cap
    display_df['Market Cap'] = display_df['Market Cap'].apply(format_large_number)

    # Format Current Price
    display_df['Current Price'] = display_df['Current Price'].apply(
        lambda x: f"${x:.2f}" if isinstance(x, (int, float)) else 'N/A'
    )

    # Format Dividend Yield
    display_df['Dividend Yield'] = display_df['Dividend Yield'].apply(format_percentage)

    # Format P/E Ratios
    for col in ['P/E Ratio', 'Forward P/E']:
        display_df[col] = display_df[col].apply(
            lambda x: f"{x:.2f}" if isinstance(x, (int, float)) and x != 'N/A' else 'N/A'
        )

    # Format 52 Week High/Low
    for col in ['52 Week High', '52 Week Low', '50 Day Avg', '200 Day Avg']:
        display_df[col] = display_df[col].apply(
            lambda x: f"${x:.2f}" if isinstance(x, (int, float)) else 'N/A'
        )

    # Format Volume
    for col in ['Volume', 'Avg Volume']:
        display_df[col] = display_df[col].apply(
            lambda x: f"{x:,}" if isinstance(x, (int, float)) else 'N/A'
        )

    # Print key metrics
    print("\nKey Metrics:")
    print("-" * 100)
    key_cols = ['Ticker', 'Company', 'Current Price', 'Market Cap', 'P/E Ratio', 'Dividend Yield']
    print(display_df[key_cols].to_string(index=False))

    print("\n\nPrice Ranges:")
    print("-" * 100)
    range_cols = ['Ticker', '52 Week High', '52 Week Low', '50 Day Avg', '200 Day Avg']
    print(display_df[range_cols].to_string(index=False))

    print("\n\nTrading Volume:")
    print("-" * 100)
    volume_cols = ['Ticker', 'Volume', 'Avg Volume']
    print(display_df[volume_cols].to_string(index=False))

    # Create visualizations
    create_visualizations(df)

    # Export to CSV
    export_data(df)

    print("\n" + "=" * 100)
    print("Dashboard generation complete!".center(100))
    print("=" * 100)


def create_visualizations(df):
    """
    Create visualization charts for the stock data

    Args:
        df (DataFrame): Stock data DataFrame
    """
    print("\n\nGenerating visualizations...")

    # Filter out N/A values for plotting
    plot_df = df.copy()

    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Biotech Stocks Dashboard - Visual Analysis', fontsize=16, fontweight='bold')

    # 1. Market Cap Comparison
    valid_market_cap = plot_df[plot_df['Market Cap'] != 'N/A'].copy()
    if not valid_market_cap.empty:
        valid_market_cap = valid_market_cap.sort_values('Market Cap', ascending=False)
        axes[0, 0].barh(valid_market_cap['Ticker'], valid_market_cap['Market Cap']/1e9)
        axes[0, 0].set_xlabel('Market Cap (Billions USD)')
        axes[0, 0].set_title('Market Capitalization Comparison')
        axes[0, 0].invert_yaxis()

        # Add value labels
        for i, v in enumerate(valid_market_cap['Market Cap']/1e9):
            axes[0, 0].text(v, i, f' ${v:.1f}B', va='center')

    # 2. Current Price Comparison
    valid_price = plot_df[plot_df['Current Price'] != 'N/A'].copy()
    if not valid_price.empty:
        valid_price = valid_price.sort_values('Current Price', ascending=False)
        colors = plt.cm.viridis(range(len(valid_price)))
        axes[0, 1].bar(valid_price['Ticker'], valid_price['Current Price'], color=colors)
        axes[0, 1].set_ylabel('Price (USD)')
        axes[0, 1].set_title('Current Stock Prices')
        axes[0, 1].tick_params(axis='x', rotation=45)

        # Add value labels
        for i, (ticker, price) in enumerate(zip(valid_price['Ticker'], valid_price['Current Price'])):
            axes[0, 1].text(i, price, f'${price:.2f}', ha='center', va='bottom', fontsize=9)

    # 3. P/E Ratio Comparison
    valid_pe = plot_df[(plot_df['P/E Ratio'] != 'N/A') & (plot_df['P/E Ratio'].notna())].copy()
    # Filter out extreme outliers for better visualization
    valid_pe = valid_pe[valid_pe['P/E Ratio'] < 100]
    if not valid_pe.empty:
        valid_pe = valid_pe.sort_values('P/E Ratio')
        axes[1, 0].barh(valid_pe['Ticker'], valid_pe['P/E Ratio'], color='coral')
        axes[1, 0].set_xlabel('P/E Ratio')
        axes[1, 0].set_title('Price-to-Earnings Ratio')
        axes[1, 0].invert_yaxis()

        # Add value labels
        for i, v in enumerate(valid_pe['P/E Ratio']):
            axes[1, 0].text(v, i, f' {v:.2f}', va='center')

    # 4. 52-Week Range
    valid_range = plot_df[(plot_df['52 Week High'] != 'N/A') &
                          (plot_df['52 Week Low'] != 'N/A') &
                          (plot_df['Current Price'] != 'N/A')].copy()
    if not valid_range.empty:
        x_pos = range(len(valid_range))

        # Plot 52-week range as error bars
        axes[1, 1].scatter(x_pos, valid_range['Current Price'], color='green',
                          s=100, zorder=3, label='Current Price')

        for i, (idx, row) in enumerate(valid_range.iterrows()):
            axes[1, 1].plot([i, i], [row['52 Week Low'], row['52 Week High']],
                           'b-', linewidth=2, alpha=0.5)

        axes[1, 1].set_xticks(x_pos)
        axes[1, 1].set_xticklabels(valid_range['Ticker'], rotation=45)
        axes[1, 1].set_ylabel('Price (USD)')
        axes[1, 1].set_title('Current Price vs 52-Week Range')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('/home/user/python-challenge/BiotechStocksDashboard/biotech_dashboard.png',
                dpi=300, bbox_inches='tight')
    print("Visualization saved to: biotech_dashboard.png")

    # Show the plot (optional - comment out if running headless)
    # plt.show()


def export_data(df):
    """
    Export stock data to CSV file

    Args:
        df (DataFrame): Stock data DataFrame
    """
    output_file = '/home/user/python-challenge/BiotechStocksDashboard/biotech_stocks_data.csv'
    df.to_csv(output_file, index=False)
    print(f"\nData exported to: {output_file}")


if __name__ == "__main__":
    try:
        create_dashboard()
    except Exception as e:
        print(f"Error creating dashboard: {str(e)}")
        import traceback
        traceback.print_exc()
