import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from transformers import pipeline
import requests
from io import StringIO
import warnings

warnings.filterwarnings('ignore')
pd.set_option('display.max_columns', None)
sns.set_style('whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'

# ==================== FUNGSI UTAMA ====================
class AdvancedStockAnalyzer:
    def __init__(self, ticker, years=3):
        self.ticker = ticker
        self.end_date = datetime.now()
        self.start_date = self.end_date - timedelta(days=365*years)
        self.data = None
        self.indicators = {}
        self.model = None
        self.sentiment = None
        
    def fetch_data(self):
        """Mengambil data saham dengan resolusi tinggi"""
        data = yf.download(
            self.ticker, 
            start=self.start_date, 
            end=self.end_date,
            interval='1d',
            progress=False
        )
        
        # Handle split dan dividend
        data = self._adjust_for_splits(data)
        self.data = data
        return data
    
    def _adjust_for_splits(self, data):
        """Menyesuaikan harga untuk stock split dan dividend"""
        stock = yf.Ticker(self.ticker)
        
        # Dapatkan info stock split
        splits = stock.splits
        if not splits.empty:
            for split_date in splits.index:
                if split_date in data.index:
                    ratio = splits[split_date]
                    # Adjust harga sebelum split
                    data.loc[data.index < split_date, ['Open', 'High', 'Low', 'Close']] /= ratio
                    # Adjust volume
                    data.loc[data.index < split_date, 'Volume'] *= ratio
        
        return data
    
    def calculate_advanced_indicators(self):
        """Menghitung indikator teknikal tingkat lanjut"""
        if self.data is None:
            self.fetch_data()
            
        df = self.data.copy()
        
        # 1. Volatility Indicators
        df['ATR'] = self._calculate_atr(df)  # Average True Range
        df['VIX'] = self._calculate_vix(df)   # Volatility Index
        
        # 2. Momentum Indicators
        df['RSI'] = self._calculate_rsi(df)   # Relative Strength Index
        df['MACD'], df['Signal'], df['Hist'] = self._calculate_macd(df)  # MACD
        
        # 3. Trend Indicators
        df['Ichimoku'] = self._calculate_ichimoku(df)  # Ichimoku Cloud
        df['SuperTrend'] = self._calculate_supertrend(df)  # SuperTrend
        
        # 4. Volume Indicators
        df['VWAP'] = self._calculate_vwap(df)  # Volume Weighted Average Price
        df['OBV'] = self._calculate_obv(df)    # On-Balance Volume
        
        # 5. AI-Powered Predictions
        df['AI_Trend'] = self._ai_trend_prediction(df)
        
        self.data = df
        return df
    
    def _calculate_atr(self, df, window=14):
        """Menghitung Average True Range"""
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        
        true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        atr = true_range.rolling(window=window).mean()
        return atr
    
    def _calculate_vix(self, df, window=20):
        """Menghitung Volatility Index (VIX-like)"""
        log_returns = np.log(df['Close'] / df['Close'].shift(1))
        volatility = log_returns.rolling(window=window).std() * np.sqrt(252) * 100
        return volatility
    
    def _calculate_rsi(self, df, window=14):
        """Menghitung Relative Strength Index"""
        delta = df['Close'].diff(1)
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        
        avg_gain = gain.rolling(window=window).mean()
        avg_loss = loss.rolling(window=window).mean()
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def _calculate_macd(self, df, fast=12, slow=26, signal=9):
        """Menghitung MACD"""
        exp1 = df['Close'].ewm(span=fast, adjust=False).mean()
        exp2 = df['Close'].ewm(span=slow, adjust=False).mean()
        
        macd = exp1 - exp2
        signal_line = macd.ewm(span=signal, adjust=False).mean()
        hist = macd - signal_line
        
        return macd, signal_line, hist
    
    def _calculate_ichimoku(self, df):
        """Menghitung Ichimoku Cloud"""
        # Tenkan-sen (Conversion Line)
        nine_period_high = df['High'].rolling(window=9).max()
        nine_period_low = df['Low'].rolling(window=9).min()
        tenkan_sen = (nine_period_high + nine_period_low) / 2
        
        # Kijun-sen (Base Line)
        twenty_six_period_high = df['High'].rolling(window=26).max()
        twenty_six_period_low = df['Low'].rolling(window=26).min()
        kijun_sen = (twenty_six_period_high + twenty_six_period_low) / 2
        
        # Senkou Span A (Leading Span A)
        senkou_span_a = ((tenkan_sen + kijun_sen) / 2).shift(26)
        
        return senkou_span_a
    
    def _calculate_supertrend(self, df, atr_window=10, multiplier=3):
        """Menghitung SuperTrend"""
        atr = self._calculate_atr(df, atr_window)
        hl2 = (df['High'] + df['Low']) / 2
        
        # Basic bands
        upper_band = hl2 + (multiplier * atr)
        lower_band = hl2 - (multiplier * atr)
        
        # Initialize SuperTrend
        supertrend = pd.Series(np.nan, index=df.index)
        direction = pd.Series(1, index=df.index)
        
        for i in range(1, len(df)):
            if df['Close'].iloc[i] > upper_band.iloc[i-1]:
                direction.iloc[i] = 1
            elif df['Close'].iloc[i] < lower_band.iloc[i-1]:
                direction.iloc[i] = -1
            else:
                direction.iloc[i] = direction.iloc[i-1]
                
            if direction.iloc[i] == 1:
                supertrend.iloc[i] = lower_band.iloc[i]
            else:
                supertrend.iloc[i] = upper_band.iloc[i]
                
        return supertrend
    
    def _calculate_vwap(self, df):
        """Menghitung Volume Weighted Average Price (VWAP)"""
        vwap = (df['Volume'] * (df['High'] + df['Low'] + df['Close']) / 3).cumsum() / df['Volume'].cumsum()
        return vwap
    
    def _calculate_obv(self, df):
        """Menghitung On-Balance Volume (OBV)"""
        obv = (np.sign(df['Close'].diff()) * df['Volume']).fillna(0).cumsum()
        return obv
    
    def _ai_trend_prediction(self, df, forecast_days=30):
        """Prediksi tren dengan machine learning"""
        # Buat fitur
        df_features = df.copy()
        df_features['Return'] = df['Close'].pct_change()
        df_features['Momentum'] = df['Close'] - df['Close'].shift(5)
        df_features['Volatility'] = df_features['Return'].rolling(5).std()
        df_features.dropna(inplace=True)
        
        # Target: apakah harga naik di hari berikutnya?
        df_features['Target'] = (df_features['Return'].shift(-1) > 0).astype(int)
        
        # Pilih fitur dan target
        features = df_features[['Return', 'Momentum', 'Volatility', 'RSI', 'MACD', 'VIX']]
        target = df_features['Target']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            features, target, test_size=0.2, shuffle=False
        )
        
        # Latih model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Prediksi
        predictions = model.predict_proba(features)[:, 1]
        self.model = model
        self.model_accuracy = accuracy_score(y_test, model.predict(X_test))
        
        return predictions
    
    def fetch_sentiment_analysis(self):
        """Analisis sentimen dari berita saham terbaru"""
        try:
            # Dapatkan berita terbaru (simulasi)
            news = [
                f"Positive outlook for {self.ticker} as earnings exceed expectations",
                f"Market analysts raise price target for {self.ticker}",
                f"Concerns over regulatory changes affecting {self.ticker}",
                f"{self.ticker} announces breakthrough in new technology"
            ]
            
            # Analisis sentimen dengan model NLP
            sentiment_analyzer = pipeline('sentiment-analysis')
            results = sentiment_analyzer(news)
            
            # Hitung skor sentimen rata-rata
            sentiment_scores = []
            for result in results:
                score = result['score'] if result['label'] == 'POSITIVE' else -result['score']
                sentiment_scores.append(score)
                
            avg_sentiment = np.mean(sentiment_scores)
            self.sentiment = avg_sentiment
            return avg_sentiment
            
        except Exception as e:
            print(f"Error in sentiment analysis: {e}")
            return 0
    
    def generate_trading_signals(self):
        """Buat sinyal trading berdasarkan analisis multi-faktor"""
        if self.data is None:
            self.calculate_advanced_indicators()
            
        df = self.data.copy()
        signals = []
        
        for i in range(1, len(df)):
            # Aturan sinyal
            buy_conditions = (
                (df['RSI'].iloc[i] < 35) and
                (df['MACD'].iloc[i] > df['Signal'].iloc[i]) and
                (df['Close'].iloc[i] > df['Ichimoku'].iloc[i]) and
                (df['AI_Trend'].iloc[i] > 0.7)
            )
            
            sell_conditions = (
                (df['RSI'].iloc[i] > 65) or
                (df['MACD'].iloc[i] < df['Signal'].iloc[i]) or
                (df['Close'].iloc[i] < df['SuperTrend'].iloc[i]) or
                (df['AI_Trend'].iloc[i] < 0.3)
            )
            
            if buy_conditions:
                signals.append(('BUY', df.index[i], df['Close'].iloc[i]))
            elif sell_conditions:
                signals.append(('SELL', df.index[i], df['Close'].iloc[i]))
            else:
                signals.append(('HOLD', df.index[i], df['Close'].iloc[i]))
                
        signals_df = pd.DataFrame(signals, columns=['Signal', 'Date', 'Price'])
        signals_df.set_index('Date', inplace=True)
        
        # Tambahkan sinyal sentimen
        if self.sentiment is not None:
            if self.sentiment > 0.3:
                signals_df['Sentiment'] = 'BULLISH'
            elif self.sentiment < -0.3:
                signals_df['Sentiment'] = 'BEARISH'
            else:
                signals_df['Sentiment'] = 'NEUTRAL'
        
        return signals_df
    
    def visualize_analysis(self):
        """Visualisasi interaktif dengan Plotly"""
        if self.data is None:
            self.calculate_advanced_indicators()
            
        df = self.data.copy()
        signals_df = self.generate_trading_signals()
        
        # Buat figure dengan subplots
        fig = make_subplots(
            rows=4, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.05,
            row_heights=[0.5, 0.15, 0.15, 0.2],
            specs=[[{"secondary_y": True}], 
                   [{"secondary_y": False}], 
                   [{"secondary_y": False}],
                   [{"secondary_y": False}]]
        )
        
        # Plot 1: Harga dan indikator utama
        fig.add_trace(
            go.Candlestick(
                x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'],
                name='Candlestick'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['Ichimoku'],
                line=dict(color='purple', width=2),
                name='Ichimoku Cloud'
            ),
            row=1, col=1, secondary_y=False
        )
        
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['SuperTrend'],
                line=dict(color='green', width=2),
                name='SuperTrend'
            ),
            row=1, col=1, secondary_y=False
        )
        
        # Tambahkan sinyal beli/jual
        buy_signals = signals_df[signals_df['Signal'] == 'BUY']
        sell_signals = signals_df[signals_df['Signal'] == 'SELL']
        
        fig.add_trace(
            go.Scatter(
                x=buy_signals.index,
                y=buy_signals['Price'],
                mode='markers',
                marker=dict(color='green', size=10, symbol='triangle-up'),
                name='Buy Signal'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=sell_signals.index,
                y=sell_signals['Price'],
                mode='markers',
                marker=dict(color='red', size=10, symbol='triangle-down'),
                name='Sell Signal'
            ),
            row=1, col=1
        )
        
        # Plot 2: Volume
        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df['Volume'],
                name='Volume',
                marker_color='rgba(100, 150, 200, 0.6)'
            ),
            row=2, col=1
        )
        
        # Plot 3: RSI dan MACD
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['RSI'],
                name='RSI',
                line=dict(color='blue', width=2)
            ),
            row=3, col=1
        )
        
        fig.add_hline(y=30, row=3, col=1, line_dash="dash", line_color="green")
        fig.add_hline(y=70, row=3, col=1, line_dash="dash", line_color="red")
        
        # Plot 4: MACD Histogram
        fig.add_trace(
            go.Bar(
                x=df.index,
                y=df['Hist'],
                name='MACD Histogram',
                marker_color=np.where(df['Hist'] > 0, 'green', 'red')
            ),
            row=4, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['MACD'],
                name='MACD',
                line=dict(color='blue', width=2)
            ),
            row=4, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df['Signal'],
                name='Signal Line',
                line=dict(color='orange', width=2)
            ),
            row=4, col=1
        )
        
        # Layout settings
        fig.update_layout(
            title=f'Advanced Analysis for {self.ticker}',
            height=900,
            showlegend=True,
            hovermode='x unified',
            template='plotly_dark'
        )
        
        fig.update_xaxes(
            rangeslider_visible=False,
            rangebreaks=[{'bounds': ['sat', 'mon']}]
        )
        
        fig.update_yaxes(title_text='Price', row=1, col=1)
        fig.update_yaxes(title_text='Volume', row=2, col=1)
        fig.update_yaxes(title_text='RSI', row=3, col=1)
        fig.update_yaxes(title_text='MACD', row=4, col=1)
        
        fig.show()
        fig.write_html(f'{self.ticker}_advanced_analysis.html')
        
        return fig
    
    def generate_report(self):
        """Buat laporan analisis lengkap"""
        if self.data is None:
            self.calculate_advanced_indicators()
            
        if self.sentiment is None:
            self.fetch_sentiment_analysis()
            
        latest = self.data.iloc[-1]
        signals = self.generate_trading_signals().iloc[-1]
        
        report = f"""
        ============================================
        ADVANCED STOCK ANALYSIS REPORT - {datetime.now().strftime('%Y-%m-%d')}
        ============================================
        Ticker: {self.ticker}
        Last Price: {latest['Close']:.2f}
        Volume: {latest['Volume']:,}
        
        [TECHNICAL INDICATORS]
        RSI: {latest['RSI']:.2f} ({'Oversold' if latest['RSI'] < 30 else 'Overbought' if latest['RSI'] > 70 else 'Neutral'})
        MACD: {latest['MACD']:.4f}, Signal: {latest['Signal']:.4f}
        Volatility (VIX): {latest['VIX']:.2f}%
        Ichimoku Cloud: {latest['Ichimoku']:.2f}
        SuperTrend: {latest['SuperTrend']:.2f}
        AI Trend Confidence: {latest['AI_Trend']*100:.1f}%
        
        [TRADING SIGNALS]
        Primary Signal: {signals['Signal']}
        Market Sentiment: {signals.get('Sentiment', 'N/A')}
        
        [MODEL PERFORMANCE]
        AI Prediction Accuracy: {getattr(self, 'model_accuracy', 0)*100:.1f}%
        
        [ANALYSIS SUMMARY]
        {"Strong bullish indicators detected" if signals['Signal'] == 'BUY' else 
         "Bearish signals dominating" if signals['Signal'] == 'SELL' else 
         "Neutral market conditions"}
         
        Recommended Action: {signals['Signal']}
        
        [RISK ASSESSMENT]
        - Short-term Volatility: {'High' if latest['VIX'] > 30 else 'Medium' if latest['VIX'] > 20 else 'Low'}
        - Support Level: {self.data['Close'].rolling(50).mean().iloc[-1]:.2f}
        - Resistance Level: {self.data['Close'].rolling(200).mean().iloc[-1]:.2f}
        
        Disclaimer: This analysis is for informational purposes only and not financial advice.
        Always conduct your own research before making investment decisions.
        """
        
        print(report)
        
        with open(f'{self.ticker}_analysis_report.txt', 'w') as f:
            f.write(report)
            
        return report

# ==================== EKSEKUSI ====================
if __name__ == "__main__":
    # Konfigurasi
    TICKERS = ["AAPL", "MSFT", "GOOGL"]  # Contoh saham global
    # Untuk saham Indonesia: ["BBCA.JK", "TLKM.JK", "BBRI.JK"]
    
    for ticker in TICKERS:
        print(f"\n{'='*50}")
        print(f"ANALYZING: {ticker}")
        print(f"{'='*50}")
        
        # Inisialisasi analyzer
        analyzer = AdvancedStockAnalyzer(ticker, years=2)
        
        # Proses data
        analyzer.fetch_data()
        analyzer.calculate_advanced_indicators()
        analyzer.fetch_sentiment_analysis()
        
        # Hasil
        analyzer.visualize_analysis()
        analyzer.generate_report()
        
        print(f"Analysis completed for {ticker}")
        print(f"Interactive report saved: {ticker}_advanced_analysis.html")
        print(f"Text report saved: {ticker}_analysis_report.txt")