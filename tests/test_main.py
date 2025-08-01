import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "AI Financial Analyst API" in response.json()["message"]

def test_health():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_analyze_stock():
    """Test stock analysis endpoint"""
    response = client.post("/api/analyze-stock", json={"ticker": "AAPL"})
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert "analysis" in data

def test_ask_general():
    """Test general question endpoint"""
    response = client.post("/api/ask-general", json={"question": "What are good investment ideas?"})
    assert response.status_code == 200
    data = response.json()
    assert data["success"] == True
    assert "response" in data

def test_market_insights():
    """Test market insights endpoint"""
    response = client.get("/api/market-insights")
    assert response.status_code == 200
    data = response.json()
    assert "market_sentiment" in data
    assert "key_sectors" in data

def test_investment_strategies():
    """Test investment strategies endpoint"""
    response = client.get("/api/investment-strategies")
    assert response.status_code == 200
    data = response.json()
    assert "conservative" in data
    assert "moderate" in data
    assert "aggressive" in data

def test_risk_assessment():
    """Test risk assessment endpoint"""
    response = client.get("/api/risk-assessment")
    assert response.status_code == 200
    data = response.json()
    assert "overall_risk" in data
    assert "sector_risks" in data

def test_sector_analysis():
    """Test sector analysis endpoint"""
    response = client.get("/api/sector-analysis")
    assert response.status_code == 200
    data = response.json()
    assert "technology" in data
    assert "healthcare" in data
    assert "financial" in data 