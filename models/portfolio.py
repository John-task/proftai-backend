from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class PortfolioPosition(BaseModel):
    symbol: str
    quantity: int
    purchase_price: float
    current_price: Optional[float] = None
    total_value: Optional[float] = None
    gain_loss: Optional[float] = None
    gain_loss_percent: Optional[float] = None

class PortfolioAnalysis(BaseModel):
    summary: str
    recommendations: List[str]
    risk_assessment: str
    total_value: float
    total_gain_loss: float
    total_gain_loss_percent: float
    positions_count: int

class PortfolioUploadRequest(BaseModel):
    positions: List[PortfolioPosition]

class PortfolioUploadResponse(BaseModel):
    success: bool
    analysis: PortfolioAnalysis
    message: Optional[str] = None 