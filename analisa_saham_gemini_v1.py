import yfinance as yf
import pandas as pd
import numpy as np
import vectorbt as vbt
from financetoolkit import Toolkit
from datetime import datetime, timedelta
import warnings

# ==============================================================================
# SETUP & CONFIGURATION
# ==============================================================================
warnings.filterwarnings("ignore", category=FutureWarning)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_rows', 100)

# --- User Configuration ---
# NOTE: A FinancialModelingPrep API key is required for fundamental data.
# Get a free key from: https://site.financialmodelingprep.com/developer
FMP_API_KEY = "4HqU2bgTfy5R3iA21TXQidXfVVdjm5CV"
EXCHANGE = "NASDAQ"  # Jakarta Stock Exchange

# Backtesting period
END_DATE = datetime.today()
START_DATE = END_DATE - timedelta(days=365 * 3)  # 3 years of data

# Fundamental Screening Criteria
MIN_ROE = 0.10  # Minimum Return on Equity
MAX_DE_RATIO = 1.5  # Maximum Debt-to-Equity Ratio
MIN_PE_RATIO = 0    # Minimum P/E Ratio (must be profitable)
MAX_PE_RATIO = 40   # Maximum P/E Ratio

# ==============================================================================
# PART 1: ESTABLISH INVESTMENT UNIVERSE
# ==============================================================================

def get_idx_tickers(api_key, exchange="NASDAQ"):
    """
    Fetches a list of all stock tickers from the specified exchange using FMP
    and formats them for yfinance (e.g., 'BBCA' -> 'BBCA.JK').
    """
    print(f"Fetching all tickers for {exchange}...")
    try:
        # Using FinanceToolkit to get the list of symbols from FMP
        toolkit = Toolkit(tickers=['AAPL'], api_key=api_key) # Dummy ticker to init
        df = toolkit.get_symbols_available(exchange=exchange)
        
        if df.empty or 'symbol' not in df.columns:
            print(f"Could not retrieve symbols for exchange {exchange}.")
            return
            
        tickers = df['symbol'].dropna().unique().tolist()
        
        # Format for yfinance
        formatted_tickers = [f"{ticker}.JK" for ticker in tickers]
        print(f"Found {len(formatted_tickers)} tickers for {exchange}.")
        return formatted_tickers
        
    except Exception as e:
        print(f"An error occurred while fetching tickers: {e}")
        return

# ==============================================================================
# PART 2: STAGE 1 - FUNDAMENTAL SCREENING
# ==============================================================================

def screen_fundamental_health(tickers, api_key):
    """
    Filters a list of tickers based on fundamental health criteria.
    
    Returns a list of tickers that pass the screen.
    """
    if not tickers:
        print("No tickers provided for fundamental screening.")
        return
        
    print(f"\nPerforming fundamental screen on {len(tickers)} tickers...")
    
    # Remove '.JK' suffix for FinanceToolkit
    base_tickers = [ticker.replace('.JK', '') for ticker in tickers]
    
    try:
        # Initialize toolkit with all base tickers
        toolkit = Toolkit(tickers=base_tickers, api_key=api_key, quarterly=False, start_date='2022-01-01')
        
        # Get relevant ratios for all companies at once
        ratios_df = toolkit.get_ratios(convert_currency=False)
        
        if ratios_df.empty:
            print("Could not retrieve fundamental ratios.")
            return
        
        # Get the most recent data for each ticker
        latest_ratios = ratios_df.groupby(level=0).last()
        
        # Apply screening criteria
        passing_tickers = latest_ratios[
            (latest_ratios['returnOnEquity'] > MIN_ROE) &
            (latest_ratios < MAX_DE_RATIO) &
            (latest_ratios > MIN_PE_RATIO) &
            (latest_ratios < MAX_PE_RATIO)
        ]
        
        passed_list = passing_tickers.index.tolist()
        
        # Re-format for yfinance
        formatted_passed_list = [f"{ticker}.JK" for ticker in passed_list]
        
        print(f"Fundamental screen complete. {len(formatted_passed_list)} tickers passed.")
        return formatted_passed_list
        
    except Exception as e:
        print(f"An error occurred during fundamental screening: {e}")
        # Fallback to returning all tickers if fundamental screen fails
        return tickers

# ==============================================================================
# PART 3: STAGE 2 - TECHNICAL BACKTESTING
# ==============================================================================

def run_technical_backtest(tickers, start_date, end_date):
    """
    Runs a vectorized backtest on a list of tickers using a composite strategy.
    
    Returns a DataFrame of ranked performance metrics.
    """
    if not tickers:
        print("No tickers passed the fundamental screen. Aborting technical backtest.")
        return pd.DataFrame()

    print(f"\nRunning technical backtest on {len(tickers)} fundamentally-sound tickers...")
    
    # Download price data for all tickers at once
    prices = vbt.YFData.download(
        tickers,
        start=start_date,
        end=end_date,
        missing_index='drop',
        interval='1d'
    ).get('Close')
    
    if prices.empty:
        print("Failed to download any price data.")
        return pd.DataFrame()
        
    print(f"Successfully downloaded price data for {prices.shape} tickers.")

    # --- Vectorized Indicator Calculation ---
    ma20 = vbt.MA.run(prices, 20)
    ma50 = vbt.MA.run(prices, 50)
    rsi = vbt.RSI.run(prices, 14)
    bbands = vbt.BBANDS.run(prices, 20, 2)
    
    # --- Vectorized Signal Generation ---
    ma_signal = ma20.ma_crossed_above(ma50)
    rsi_signal = rsi.rsi_crossed_below(30)
    bb_signal = prices < bbands.lower
    
    # Composite entry signal: MA crossover OR RSI oversold OR BB break
    entries = ma_signal | rsi_signal | bb_signal

    # Exit signal: Price crosses below the 50-day MA
    exits = prices.vbt.crossed_below(ma50.ma)

    # --- Portfolio Simulation ---
    portfolio = vbt.Portfolio.from_signals(
        prices,
        entries,
        exits,
        init_cash=100000,
        freq='1D',
        fees=0.001,  # 0.1% fee per trade
        slippage=0.001 # 0.1% slippage per trade
    )
    
    # --- Performance Analysis & Ranking ---
    print("Backtest simulation complete. Generating performance report...")
    
    performance_metrics = {
        'Total Return [%]': portfolio.total_return() * 100,
        'Sharpe Ratio': portfolio.sharpe_ratio(),
        'Max Drawdown [%]': portfolio.max_drawdown() * 100,
        'Profit Factor': portfolio.profit_factor(),
        'Win Rate [%]': portfolio.trades.win_rate() * 100,
        'Total Trades': portfolio.trades.count()
    }
    
    results_df = pd.DataFrame(performance_metrics)
    
    # Filter out stocks with no trades or poor performance
    results_df = results_df > 5
    
    # Rank by Sharpe Ratio
    ranked_results = results_df.sort_values(by='Sharpe Ratio', ascending=False)
    
    return ranked_results

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

if __name__ == "__main__":
    if FMP_API_KEY == "4HqU2bgTfy5R3iA21TXQidXfVVdjm5CV":
        print("="*80)
        print("WARNING: Please replace 'FMP KEY' with your actual key.")
        print("Fundamental screening will be skipped without a valid key.")
        print("="*80)
        use_fundamental_screen = False
    else:
        use_fundamental_screen = True

    # 1. Get all tickers for the exchange
    all_tickers = get_idx_tickers(FMP_API_KEY, EXCHANGE)
    
    if not all_tickers:
        print("Could not retrieve ticker list. Exiting.")
    else:
        if use_fundamental_screen:
            # 2. Run Stage 1: Fundamental Screening
            qualified_tickers = screen_fundamental_health(all_tickers, FMP_API_KEY)
        else:
            print("\nSkipping fundamental screen as no API key was provided.")
            qualified_tickers = all_tickers
        
        # 3. Run Stage 2: Technical Backtesting
        final_report = run_technical_backtest(qualified_tickers, START_DATE, END_DATE)
        
        # 4. Display Final Report
        if not final_report.empty:
            print("\n" + "="*80)
            print("HYBRID SCREENING ENGINE - FINAL REPORT")
            print("="*80)
            print(f"Top performing stocks on the {EXCHANGE} based on a 3-year backtest, ranked by Sharpe Ratio:")
            print(final_report.head(20))
            
            # Save report to CSV
            report_filename = f"idx_screener_report_{datetime.now().strftime('%Y%m%d')}.csv"
            final_report.to_csv(report_filename)
            print(f"\nFull report saved to '{report_filename}'")
        else:
            print("\nNo stocks met the criteria for the final report.")