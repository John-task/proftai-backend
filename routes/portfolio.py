from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import pandas as pd
from typing import List, Dict, Any
import io

from services.polygon import PolygonService
from services.openai_api import OpenAIService
from models.portfolio import PortfolioUploadRequest, PortfolioUploadResponse, PortfolioAnalysis

router = APIRouter()
polygon_service = PolygonService()
openai_service = OpenAIService()

@router.post("/upload-portfolio")
async def upload_portfolio(file: UploadFile = File(...)):
    """Upload and analyze portfolio CSV file"""
    try:
        # Validate file type
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="File must be a CSV")
        
        # Read CSV content
        content = await file.read()
        df = pd.read_csv(io.StringIO(content.decode('utf-8')))
        
        # Validate required columns
        required_columns = ['Symbol', 'Quantity', 'Purchase Price']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise HTTPException(
                status_code=400, 
                detail=f"Missing required columns: {missing_columns}"
            )
        
        # Convert to list of dictionaries
        positions = []
        for _, row in df.iterrows():
            position = {
                'symbol': row['Symbol'].upper(),
                'quantity': int(row['Quantity']),
                'purchase_price': float(row['Purchase Price'])
            }
            positions.append(position)
        
        # Get AI analysis
        analysis = openai_service.analyze_portfolio(positions)
        
        # Calculate additional metrics
        total_value = sum(pos['quantity'] * pos['purchase_price'] for pos in positions)
        
        # Create response
        portfolio_analysis = PortfolioAnalysis(
            summary=analysis['summary'],
            recommendations=analysis['recommendations'],
            risk_assessment=analysis['risk_assessment'],
            total_value=total_value,
            total_gain_loss=analysis.get('total_gain_loss', 0),
            total_gain_loss_percent=analysis.get('total_gain_loss_percent', 0),
            positions_count=len(positions)
        )
        
        return PortfolioUploadResponse(
            success=True,
            analysis=portfolio_analysis,
            message="Portfolio analyzed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing portfolio: {str(e)}")

@router.post("/analyze-portfolio")
async def analyze_portfolio(request: PortfolioUploadRequest):
    """Analyze portfolio from JSON payload"""
    try:
        # Convert to list of dictionaries
        positions = []
        for pos in request.positions:
            position = {
                'symbol': pos.symbol.upper(),
                'quantity': pos.quantity,
                'purchase_price': pos.purchase_price
            }
            positions.append(position)
        
        # Get AI analysis
        analysis = openai_service.analyze_portfolio(positions)
        
        # Calculate additional metrics
        total_value = sum(pos['quantity'] * pos['purchase_price'] for pos in positions)
        
        # Create response
        portfolio_analysis = PortfolioAnalysis(
            summary=analysis['summary'],
            recommendations=analysis['recommendations'],
            risk_assessment=analysis['risk_assessment'],
            total_value=total_value,
            total_gain_loss=analysis.get('total_gain_loss', 0),
            total_gain_loss_percent=analysis.get('total_gain_loss_percent', 0),
            positions_count=len(positions)
        )
        
        return PortfolioUploadResponse(
            success=True,
            analysis=portfolio_analysis,
            message="Portfolio analyzed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing portfolio: {str(e)}")

@router.get("/portfolio-summary")
async def get_portfolio_summary():
    """Get portfolio summary (mock data for now)"""
    return {
        "total_value": 50000,
        "total_gain_loss": 2500,
        "total_gain_loss_percent": 5.0,
        "positions_count": 8,
        "top_performers": ["AAPL", "MSFT", "NVDA"],
        "sectors": {
            "Technology": 60,
            "Healthcare": 20,
            "Consumer": 20
        }
    } 