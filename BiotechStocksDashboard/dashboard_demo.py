#!/usr/bin/env python3
"""
Biotech Stocks Dashboard - Demo Version
A comprehensive dashboard displaying key metrics for the top 10 biotech stocks
This demo version uses sample data to demonstrate functionality.
"""

import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

# Configure plotting style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Top 10 Biotech Stocks - Sample Data
# Note: In production, this data would be fetched from Yahoo Finance API
SAMPLE_STOCK_DATA = [
    {
        'Ticker': 'JNJ',
        'Company': 'Johnson & Johnson',
        'Current Price': 157.23,
        'Market Cap': 376450000000,  # $376.45B
        'P/E Ratio': 15.32,
        'Forward P/E': 14.85,
        '52 Week High': 168.85,
        '52 Week Low': 143.13,
        'Dividend Yield': 0.0285,  # 2.85%
        '50 Day Avg': 153.45,
        '200 Day Avg': 155.78,
        'Volume': 8523000,
        'Avg Volume': 7856000
    },
    {
        'Ticker': 'PFE',
        'Company': 'Pfizer',
        'Current Price': 28.45,
        'Market Cap': 160230000000,  # $160.23B
        'P/E Ratio': 45.67,
        'Forward P/E': 10.23,
        '52 Week High': 31.54,
        '52 Week Low': 25.20,
        'Dividend Yield': 0.0612,  # 6.12%
        '50 Day Avg': 27.89,
        '200 Day Avg': 28.12,
        'Volume': 42560000,
        'Avg Volume': 38745000
    },
    {
        'Ticker': 'ABBV',
        'Company': 'AbbVie',
        'Current Price': 184.56,
        'Market Cap': 325890000000,  # $325.89B
        'P/E Ratio': 35.42,
        'Forward P/E': 15.67,
        '52 Week High': 196.45,
        '52 Week Low': 149.32,
        'Dividend Yield': 0.0345,  # 3.45%
        '50 Day Avg': 178.23,
        '200 Day Avg': 172.45,
        'Volume': 5234000,
        'Avg Volume': 4987000
    },
    {
        'Ticker': 'AMGN',
        'Company': 'Amgen',
        'Current Price': 287.34,
        'Market Cap': 153670000000,  # $153.67B
        'P/E Ratio': 18.45,
        'Forward P/E': 13.89,
        '52 Week High': 295.78,
        '52 Week Low': 245.56,
        'Dividend Yield': 0.0312,  # 3.12%
        '50 Day Avg': 282.56,
        '200 Day Avg': 275.34,
        'Volume': 2678000,
        'Avg Volume': 2456000
    },
    {
        'Ticker': 'GILD',
        'Company': 'Gilead Sciences',
        'Current Price': 92.78,
        'Market Cap': 115340000000,  # $115.34B
        'P/E Ratio': 28.67,
        'Forward P/E': 11.45,
        '52 Week High': 97.45,
        '52 Week Low': 62.34,
        'Dividend Yield': 0.0398,  # 3.98%
        '50 Day Avg': 88.23,
        '200 Day Avg': 82.56,
        'Volume': 7845000,
        'Avg Volume': 7234000
    },
    {
        'Ticker': 'MRNA',
        'Company': 'Moderna',
        'Current Price': 45.67,
        'Market Cap': 17230000000,  # $17.23B
        'P/E Ratio': 8.34,
        'Forward P/E': 15.23,
        '52 Week High': 170.47,
        '52 Week Low': 42.56,
        'Dividend Yield': 0.0,  # No dividend
        '50 Day Avg': 52.34,
        '200 Day Avg': 95.67,
        'Volume': 15678000,
        'Avg Volume': 14234000
    },
    {
        'Ticker': 'REGN',
        'Company': 'Regeneron Pharmaceuticals',
        'Current Price': 1056.34,
        'Market Cap': 115890000000,  # $115.89B
        'P/E Ratio': 22.45,
        'Forward P/E': 18.67,
        '52 Week High': 1134.56,
        '52 Week Low': 835.23,
        'Dividend Yield': 0.0,  # No dividend
        '50 Day Avg': 1023.45,
        '200 Day Avg': 982.34,
        'Volume': 678000,
        'Avg Volume': 645000
    },
    {
        'Ticker': 'VRTX',
        'Company': 'Vertex Pharmaceuticals',
        'Current Price': 478.23,
        'Market Cap': 123450000000,  # $123.45B
        'P/E Ratio': 26.78,
        'Forward P/E': 20.34,
        '52 Week High': 495.67,
        '52 Week Low': 348.90,
        'Dividend Yield': 0.0,  # No dividend
        '50 Day Avg': 465.34,
        '200 Day Avg': 445.67,
        'Volume': 1234000,
        'Avg Volume': 1156000
    },
    {
        'Ticker': 'BNTX',
        'Company': 'BioNTech',
        'Current Price': 112.45,
        'Market Cap': 27340000000,  # $27.34B
        'P/E Ratio': 4.89,
        'Forward P/E': 8.67,
        '52 Week High': 154.32,
        '52 Week Low': 76.45,
        'Dividend Yield': 0.0,  # No dividend
        '50 Day Avg': 105.67,
        '200 Day Avg': 115.23,
        'Volume': 2345000,
        'Avg Volume': 2134000
    },
    {
        'Ticker': 'BIIB',
        'Company': 'Biogen',
        'Current Price': 198.67,
        'Market Cap': 28450000000,  # $28.45B
        'P/E Ratio': 14.56,
        'Forward P/E': 12.34,
        '52 Week High': 225.78,
        '52 Week Low': 181.23,
        'Dividend Yield': 0.0,  # No dividend
        '50 Day Avg': 192.34,
        '200 Day Avg': 201.45,
        'Volume': 1567000,
        'Avg Volume': 1423000
    }
]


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
    if num == 'N/A' or num is None or num == 0.0:
        return 'N/A'
    return f"{num*100:.2f}%"


def create_dashboard():
    """
    Create and display the biotech stocks dashboard
    """
    print("=" * 100)
    print("BIOTECH STOCKS DASHBOARD - DEMO VERSION".center(100))
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}".center(100))
    print("=" * 100)
    print("\nNote: This demo uses sample data. For live data, install yfinance and use dashboard.py")
    print()

    # Create DataFrame from sample data
    df = pd.DataFrame(SAMPLE_STOCK_DATA)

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

    # Calculate and display some analytics
    print("\n\n" + "=" * 100)
    print("ANALYTICS & INSIGHTS".center(100))
    print("=" * 100)

    # Sort by market cap and display top 5
    top_5_by_market_cap = df.nlargest(5, 'Market Cap')
    print("\nTop 5 by Market Capitalization:")
    print("-" * 50)
    for idx, row in top_5_by_market_cap.iterrows():
        print(f"{row['Ticker']:6} - {row['Company']:35} {format_large_number(row['Market Cap'])}")

    # Identify stocks with best dividend yield
    dividend_stocks = df[df['Dividend Yield'] > 0].sort_values('Dividend Yield', ascending=False)
    if not dividend_stocks.empty:
        print("\nTop Dividend Yielding Stocks:")
        print("-" * 50)
        for idx, row in dividend_stocks.head(5).iterrows():
            print(f"{row['Ticker']:6} - {row['Company']:35} {format_percentage(row['Dividend Yield'])}")

    # Identify stocks trading near 52-week high
    df['% from 52W High'] = ((df['Current Price'] - df['52 Week High']) / df['52 Week High'] * 100)
    near_high = df[df['% from 52W High'] > -10].sort_values('% from 52W High', ascending=False)
    print("\nStocks Near 52-Week High (within 10%):")
    print("-" * 50)
    for idx, row in near_high.iterrows():
        print(f"{row['Ticker']:6} - {row['Company']:35} {row['% from 52W High']:+.2f}%")

    # Create visualizations
    create_visualizations(df)

    # Export to CSV
    export_data(df)

    print("\n" + "=" * 100)
    print("Dashboard generation complete!".center(100))
    print("=" * 100)
    print("\nFiles generated:")
    print("  - biotech_dashboard_demo.png (visualizations)")
    print("  - biotech_stocks_data_demo.csv (raw data)")


def create_visualizations(df):
    """
    Create visualization charts for the stock data

    Args:
        df (DataFrame): Stock data DataFrame
    """
    print("\n\nGenerating visualizations...")

    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Biotech Stocks Dashboard - Visual Analysis (Demo Data)', fontsize=16, fontweight='bold')

    # 1. Market Cap Comparison
    market_cap_sorted = df.sort_values('Market Cap', ascending=False)
    axes[0, 0].barh(market_cap_sorted['Ticker'], market_cap_sorted['Market Cap']/1e9)
    axes[0, 0].set_xlabel('Market Cap (Billions USD)')
    axes[0, 0].set_title('Market Capitalization Comparison')
    axes[0, 0].invert_yaxis()

    # Add value labels
    for i, v in enumerate(market_cap_sorted['Market Cap']/1e9):
        axes[0, 0].text(v, i, f' ${v:.1f}B', va='center')

    # 2. Current Price Comparison
    price_sorted = df.sort_values('Current Price', ascending=False)
    colors = plt.cm.viridis(range(len(price_sorted)))
    axes[0, 1].bar(price_sorted['Ticker'], price_sorted['Current Price'], color=colors)
    axes[0, 1].set_ylabel('Price (USD)')
    axes[0, 1].set_title('Current Stock Prices')
    axes[0, 1].tick_params(axis='x', rotation=45)

    # Add value labels
    for i, (ticker, price) in enumerate(zip(price_sorted['Ticker'], price_sorted['Current Price'])):
        axes[0, 1].text(i, price, f'${price:.2f}', ha='center', va='bottom', fontsize=9)

    # 3. P/E Ratio Comparison
    pe_sorted = df.sort_values('P/E Ratio')
    axes[1, 0].barh(pe_sorted['Ticker'], pe_sorted['P/E Ratio'], color='coral')
    axes[1, 0].set_xlabel('P/E Ratio')
    axes[1, 0].set_title('Price-to-Earnings Ratio')
    axes[1, 0].invert_yaxis()

    # Add value labels
    for i, v in enumerate(pe_sorted['P/E Ratio']):
        axes[1, 0].text(v, i, f' {v:.2f}', va='center')

    # 4. 52-Week Range
    x_pos = range(len(df))

    # Plot 52-week range as error bars
    axes[1, 1].scatter(x_pos, df['Current Price'], color='green',
                      s=100, zorder=3, label='Current Price')

    for i, (idx, row) in enumerate(df.iterrows()):
        axes[1, 1].plot([i, i], [row['52 Week Low'], row['52 Week High']],
                       'b-', linewidth=2, alpha=0.5)

    axes[1, 1].set_xticks(x_pos)
    axes[1, 1].set_xticklabels(df['Ticker'], rotation=45)
    axes[1, 1].set_ylabel('Price (USD)')
    axes[1, 1].set_title('Current Price vs 52-Week Range')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('/home/user/python-challenge/BiotechStocksDashboard/biotech_dashboard_demo.png',
                dpi=300, bbox_inches='tight')
    print("✓ Visualization saved to: biotech_dashboard_demo.png")


def export_data(df):
    """
    Export stock data to CSV file

    Args:
        df (DataFrame): Stock data DataFrame
    """
    output_file = '/home/user/python-challenge/BiotechStocksDashboard/biotech_stocks_data_demo.csv'
    df.to_csv(output_file, index=False)
    print(f"✓ Data exported to: biotech_stocks_data_demo.csv")


if __name__ == "__main__":
    try:
        create_dashboard()
    except Exception as e:
        print(f"Error creating dashboard: {str(e)}")
        import traceback
        traceback.print_exc()
