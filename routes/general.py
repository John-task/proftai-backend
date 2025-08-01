from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any

from services.openai_api import OpenAIService

router = APIRouter()
openai_service = OpenAIService()

class GeneralQuestionRequest(BaseModel):
    question: str

class GeneralQuestionResponse(BaseModel):
    response: str
    success: bool
    message: str = "Question answered successfully"

@router.post("/ask-general")
async def ask_general_question(request: GeneralQuestionRequest):
    """Answer general investment questions"""
    try:
        response = openai_service.answer_general_question(request.question)
        
        return GeneralQuestionResponse(
            response=response,
            success=True
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")

@router.get("/market-insights")
async def get_market_insights():
    """Get current market insights"""
    try:
        insights = {
            "market_sentiment": "BULLISH",
            "key_sectors": [
                {
                    "name": "Technology",
                    "performance": "STRONG",
                    "trend": "UPTREND",
                    "key_stocks": ["AAPL", "MSFT", "GOOGL", "NVDA"]
                },
                {
                    "name": "Healthcare",
                    "performance": "MIXED",
                    "trend": "SIDEWAYS",
                    "key_stocks": ["JNJ", "PFE", "UNH", "ABBV"]
                },
                {
                    "name": "Financial",
                    "performance": "WEAK",
                    "trend": "DOWNTREND",
                    "key_stocks": ["JPM", "BAC", "WFC", "GS"]
                }
            ],
            "market_events": [
                "Fed policy decisions affecting market sentiment",
                "Earnings season showing mixed results",
                "AI sector continues strong momentum",
                "Energy prices stabilizing"
            ],
            "recommendations": [
                "Focus on quality growth stocks",
                "Consider defensive positions",
                "Monitor Fed policy changes",
                "Diversify across sectors"
            ]
        }
        
        return insights
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching market insights: {str(e)}")

@router.get("/investment-strategies")
async def get_investment_strategies():
    """Get investment strategy recommendations"""
    try:
        strategies = {
            "conservative": {
                "description": "Low-risk, income-focused approach",
                "allocation": {
                    "bonds": 60,
                    "large_cap": 30,
                    "cash": 10
                },
                "recommended_stocks": ["JNJ", "PG", "KO", "XOM"],
                "risk_level": "LOW"
            },
            "moderate": {
                "description": "Balanced growth and income approach",
                "allocation": {
                    "large_cap": 50,
                    "mid_cap": 25,
                    "bonds": 20,
                    "cash": 5
                },
                "recommended_stocks": ["AAPL", "MSFT", "JPM", "V"],
                "risk_level": "MEDIUM"
            },
            "aggressive": {
                "description": "High-growth, high-risk approach",
                "allocation": {
                    "growth_stocks": 70,
                    "international": 20,
                    "cash": 10
                },
                "recommended_stocks": ["NVDA", "TSLA", "AMZN", "META"],
                "risk_level": "HIGH"
            }
        }
        
        return strategies
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching strategies: {str(e)}")

@router.get("/risk-assessment")
async def get_risk_assessment():
    """Get current market risk assessment"""
    try:
        risk_assessment = {
            "overall_risk": "MODERATE",
            "volatility_index": 25.5,
            "sector_risks": {
                "technology": "LOW",
                "healthcare": "MEDIUM",
                "financial": "HIGH",
                "energy": "MEDIUM",
                "consumer": "LOW"
            },
            "market_factors": [
                "Inflation concerns moderating",
                "Fed policy uncertainty",
                "Geopolitical tensions",
                "Earnings growth expectations"
            ],
            "recommendations": [
                "Maintain diversified portfolio",
                "Consider defensive positions",
                "Monitor economic indicators",
                "Stay informed on Fed policy"
            ]
        }
        
        return risk_assessment
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error assessing risk: {str(e)}")

@router.get("/sector-analysis")
async def get_sector_analysis():
    """Get detailed sector analysis"""
    try:
        sector_analysis = {
            "technology": {
                "performance": "EXCELLENT",
                "trend": "STRONG_UPTREND",
                "key_drivers": ["AI innovation", "Cloud computing", "Digital transformation"],
                "top_stocks": ["AAPL", "MSFT", "GOOGL", "NVDA"],
                "risk_factors": ["Valuation concerns", "Regulatory scrutiny"],
                "outlook": "BULLISH"
            },
            "healthcare": {
                "performance": "GOOD",
                "trend": "SIDEWAYS",
                "key_drivers": ["Innovation", "Aging population", "Biotech advances"],
                "top_stocks": ["JNJ", "PFE", "UNH", "ABBV"],
                "risk_factors": ["Regulatory changes", "Patent expirations"],
                "outlook": "NEUTRAL"
            },
            "financial": {
                "performance": "POOR",
                "trend": "DOWNTREND",
                "key_drivers": ["Interest rates", "Economic growth", "Regulation"],
                "top_stocks": ["JPM", "BAC", "WFC", "GS"],
                "risk_factors": ["Economic slowdown", "Credit quality"],
                "outlook": "BEARISH"
            },
            "energy": {
                "performance": "MIXED",
                "trend": "SIDEWAYS",
                "key_drivers": ["Oil prices", "Clean energy transition", "Geopolitics"],
                "top_stocks": ["XOM", "CVX", "COP", "EOG"],
                "risk_factors": ["Price volatility", "Policy changes"],
                "outlook": "NEUTRAL"
            }
        }
        
        return sector_analysis
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing sectors: {str(e)}") 