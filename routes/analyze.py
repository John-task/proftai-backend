from fastapi import APIRouter, Query, HTTPException
from typing import Dict, Any

from services.polygon import PolygonService
from services.openai_api import OpenAIService
from models.stock import StockAnalysisRequest, StockAnalysisResponse, StockAnalysis

router = APIRouter()
polygon_service = PolygonService()
openai_service = OpenAIService()

@router.post("/analyze-stock")
async def analyze_stock(request: StockAnalysisRequest):
    """Analyze a specific stock ticker"""
    try:
        ticker = request.ticker.upper()
        
        # Get stock data from Polygon
        stock_data = polygon_service.get_stock_metrics(ticker)
        
        # Get price history
        price_history = polygon_service.get_price_history(ticker, days=30)
        
        # Get AI analysis
        ai_analysis = openai_service.analyze_stock(ticker, stock_data)
        
        # Create comprehensive analysis response
        analysis = StockAnalysis(
            ticker=ticker,
            summary=ai_analysis['summary'],
            valuation=ai_analysis['valuation'],
            technical=ai_analysis['technical'],
            options=ai_analysis['options'],
            risk=ai_analysis['risk'],
            price_history=price_history
        )
        
        return StockAnalysisResponse(
            success=True,
            analysis=analysis,
            message="Stock analysis completed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing stock: {str(e)}")

@router.get("/analyze-stock")
async def analyze_stock_get(ticker: str = Query(..., description="Stock ticker symbol")):
    """Analyze a specific stock ticker (GET method)"""
    try:
        ticker = ticker.upper()
        
        # Get stock data from Polygon
        stock_data = polygon_service.get_stock_metrics(ticker)
        
        # Get price history
        price_history = polygon_service.get_price_history(ticker, days=30)
        
        # Get AI analysis
        ai_analysis = openai_service.analyze_stock(ticker, stock_data)
        
        # Create comprehensive analysis response
        analysis = StockAnalysis(
            ticker=ticker,
            summary=ai_analysis['summary'],
            valuation=ai_analysis['valuation'],
            technical=ai_analysis['technical'],
            options=ai_analysis['options'],
            risk=ai_analysis['risk'],
            price_history=price_history
        )
        
        return StockAnalysisResponse(
            success=True,
            analysis=analysis,
            message="Stock analysis completed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing stock: {str(e)}")

@router.get("/stock-data/{symbol}")
async def get_stock_data(symbol: str):
    """Get basic stock data for a symbol"""
    try:
        symbol = symbol.upper()
        stock_data = polygon_service.get_stock_metrics(symbol)
        
        return {
            "symbol": symbol,
            "current_price": stock_data.get('current_price', 0),
            "market_cap": stock_data.get('market_cap', 0),
            "pe_ratio": stock_data.get('pe_ratio', 0),
            "dividend_yield": stock_data.get('dividend_yield', 0),
            "volume": stock_data.get('volume', 0),
            "change_percent": stock_data.get('change_percent', 0),
            "peg": stock_data.get('peg', 0),
            "rsi": stock_data.get('rsi', 0)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stock data: {str(e)}")

@router.get("/stock-price/{symbol}")
async def get_stock_price(symbol: str):
    """Get current stock price"""
    try:
        symbol = symbol.upper()
        stock_data = polygon_service.get_stock_metrics(symbol)
        
        return {
            "symbol": symbol,
            "price": stock_data.get('current_price', 0),
            "change_percent": stock_data.get('change_percent', 0),
            "volume": stock_data.get('volume', 0)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stock price: {str(e)}")

@router.get("/stock-history/{symbol}")
async def get_stock_history(symbol: str, days: int = 30):
    """Get historical price data for a stock"""
    try:
        symbol = symbol.upper()
        price_history = polygon_service.get_price_history(symbol, days)
        
        return {
            "symbol": symbol,
            "history": price_history,
            "days": days
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching stock history: {str(e)}") 