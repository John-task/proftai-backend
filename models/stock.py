from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class StockData(BaseModel):
    ticker: str
    current_price: float
    market_cap: Optional[float] = None
    pe_ratio: Optional[float] = None
    dividend_yield: Optional[float] = None
    volume: Optional[int] = None
    change_percent: Optional[float] = None

class ValuationAnalysis(BaseModel):
    fair_value: float
    recommendation: str
    reasoning: str
    risk_level: str

class TechnicalAnalysis(BaseModel):
    trend: str
    support_level: float
    resistance_level: float
    rsi: float
    macd_signal: str

class OptionsStrategy(BaseModel):
    strategy_type: str
    description: str
    risk_reward: str
    suggested_strikes: List[float]

class RiskAssessment(BaseModel):
    overall_risk: str
    volatility: str
    sector_risk: str
    market_risk: str

class StockAnalysis(BaseModel):
    ticker: str
    summary: str
    valuation: ValuationAnalysis
    technical: TechnicalAnalysis
    options: OptionsStrategy
    risk: RiskAssessment
    price_history: List[Dict[str, Any]]

class StockAnalysisRequest(BaseModel):
    ticker: str

class StockAnalysisResponse(BaseModel):
    success: bool
    analysis: StockAnalysis
    message: Optional[str] = None 