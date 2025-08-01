import os
import requests
from typing import Dict, Any, Optional
from models.stock import StockData

class PolygonService:
    def __init__(self):
        self.api_key = os.getenv("POLYGON_API_KEY")
        self.base_url = "https://api.polygon.io"
    
    def get_stock_metrics(self, ticker: str) -> Dict[str, Any]:
        """Get comprehensive stock metrics from Polygon.io"""
        if not self.api_key:
            return self._get_mock_data(ticker)
        
        try:
            # Get current price and basic info
            price_data = self._get_current_price(ticker)
            
            # Get additional metrics
            metrics_data = self._get_stock_metrics(ticker)
            
            return {
                "ticker": ticker,
                "current_price": price_data.get("price", 0),
                "market_cap": metrics_data.get("market_cap", 0),
                "pe_ratio": metrics_data.get("pe_ratio", 0),
                "dividend_yield": metrics_data.get("dividend_yield", 0),
                "volume": price_data.get("volume", 0),
                "change_percent": price_data.get("change_percent", 0),
                "peg": metrics_data.get("peg", 1.5),
                "rsi": metrics_data.get("rsi", 50),
                "support_level": price_data.get("price", 0) * 0.95,
                "resistance_level": price_data.get("price", 0) * 1.05
            }
        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")
            return self._get_mock_data(ticker)
    
    def _get_current_price(self, ticker: str) -> Dict[str, Any]:
        """Get current stock price from Polygon"""
        url = f"{self.base_url}/v2/snapshot/locale/us/markets/stocks/tickers/{ticker}"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            if "results" in data and data["results"]:
                result = data["results"]
                return {
                    "price": result.get("last", {}).get("p", 0),
                    "volume": result.get("last", {}).get("s", 0),
                    "change_percent": result.get("last", {}).get("c", 0)
                }
        return {}
    
    def _get_stock_metrics(self, ticker: str) -> Dict[str, Any]:
        """Get additional stock metrics"""
        url = f"{self.base_url}/v3/reference/tickers/{ticker}"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            if "results" in data:
                result = data["results"]
                return {
                    "market_cap": result.get("market_cap", 0),
                    "pe_ratio": result.get("pe_ratio", 0),
                    "dividend_yield": result.get("dividend_yield", 0)
                }
        return {}
    
    def _get_mock_data(self, ticker: str) -> Dict[str, Any]:
        """Return mock data when API key is not available"""
        mock_prices = {
            "AAPL": 180.50,
            "MSFT": 320.75,
            "GOOGL": 135.20,
            "TSLA": 240.30,
            "NVDA": 450.80,
            "AMZN": 145.60,
            "META": 280.90,
            "NFLX": 380.45
        }
        
        base_price = mock_prices.get(ticker.upper(), 150.00)
        
        return {
            "ticker": ticker.upper(),
            "current_price": base_price,
            "market_cap": base_price * 1000000000,  # Mock market cap
            "pe_ratio": 25.4,
            "dividend_yield": 2.1,
            "volume": 1000000,
            "change_percent": 2.5,
            "peg": 1.85,
            "rsi": 65,
            "support_level": base_price * 0.95,
            "resistance_level": base_price * 1.05
        }
    
    def get_price_history(self, ticker: str, days: int = 30) -> list:
        """Get historical price data"""
        if not self.api_key:
            return self._get_mock_price_history(ticker, days)
        
        try:
            url = f"{self.base_url}/v2/aggs/ticker/{ticker}/range/1/day/2024-01-01/2024-12-31"
            headers = {"Authorization": f"Bearer {self.api_key}"}
            
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                if "results" in data:
                    return [
                        {
                            "date": result["t"],
                            "price": result["c"],
                            "volume": result["v"]
                        }
                        for result in data["results"][-days:]
                    ]
        except Exception as e:
            print(f"Error fetching price history for {ticker}: {e}")
        
        return self._get_mock_price_history(ticker, days)
    
    def _get_mock_price_history(self, ticker: str, days: int) -> list:
        """Return mock price history"""
        base_price = 150.00
        history = []
        
        for i in range(days):
            price = base_price + (i * 0.5) + (i % 3 - 1) * 2
            history.append({
                "date": f"2024-{i//30 + 1:02d}-{(i % 30) + 1:02d}",
                "price": round(price, 2),
                "volume": 1000000 + (i * 10000)
            })
        
        return history 