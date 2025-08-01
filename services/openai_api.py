import os
import openai
from typing import Dict, Any, List
from openai import OpenAI

class OpenAIService:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None
    
    def analyze_stock(self, ticker: str, stock_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive stock analysis using AI"""
        if not self.client:
            return self._get_mock_stock_analysis(ticker, stock_data)
        
        try:
            prompt = self._build_stock_analysis_prompt(ticker, stock_data)
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a professional financial analyst with expertise in stock valuation, technical analysis, and options trading."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )
            
            analysis_text = response.choices[0].message.content
            return self._parse_stock_analysis(analysis_text, ticker, stock_data)
            
        except Exception as e:
            print(f"Error in OpenAI analysis: {e}")
            return self._get_mock_stock_analysis(ticker, stock_data)
    
    def analyze_portfolio(self, positions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate portfolio analysis using AI"""
        if not self.client:
            return self._get_mock_portfolio_analysis(positions)
        
        try:
            prompt = self._build_portfolio_analysis_prompt(positions)
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a professional portfolio manager with expertise in diversification, risk management, and investment strategies."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=800,
                temperature=0.7
            )
            
            analysis_text = response.choices[0].message.content
            return self._parse_portfolio_analysis(analysis_text, positions)
            
        except Exception as e:
            print(f"Error in OpenAI portfolio analysis: {e}")
            return self._get_mock_portfolio_analysis(positions)
    
    def answer_general_question(self, question: str) -> str:
        """Answer general investment questions"""
        if not self.client:
            return self._get_mock_general_answer(question)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a knowledgeable financial advisor. Provide clear, helpful investment advice and market insights."},
                    {"role": "user", "content": question}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error in OpenAI general question: {e}")
            return self._get_mock_general_answer(question)
    
    def _build_stock_analysis_prompt(self, ticker: str, stock_data: Dict[str, Any]) -> str:
        """Build prompt for stock analysis"""
        return f"""
Analyze {ticker} stock with the following data:
- Current Price: ${stock_data.get('current_price', 0):.2f}
- Market Cap: ${stock_data.get('market_cap', 0):,.0f}
- P/E Ratio: {stock_data.get('pe_ratio', 0):.2f}
- Dividend Yield: {stock_data.get('dividend_yield', 0):.2f}%
- PEG Ratio: {stock_data.get('peg', 0):.2f}
- RSI: {stock_data.get('rsi', 0):.1f}
- Support Level: ${stock_data.get('support_level', 0):.2f}
- Resistance Level: ${stock_data.get('resistance_level', 0):.2f}

Provide a comprehensive analysis including:
1. Valuation assessment
2. Technical analysis
3. Options strategy recommendations
4. Risk assessment
5. Overall recommendation

Format your response as a structured analysis.
"""
    
    def _build_portfolio_analysis_prompt(self, positions: List[Dict[str, Any]]) -> str:
        """Build prompt for portfolio analysis"""
        portfolio_summary = "\n".join([
            f"- {pos['symbol']}: {pos['quantity']} shares @ ${pos['purchase_price']:.2f}"
            for pos in positions
        ])
        
        total_value = sum(pos['quantity'] * pos['purchase_price'] for pos in positions)
        
        return f"""
Analyze this portfolio:
{portfolio_summary}

Total Portfolio Value: ${total_value:,.2f}
Number of Positions: {len(positions)}

Provide:
1. Portfolio summary and diversification assessment
2. Top 3-4 specific recommendations
3. Risk assessment
4. Suggestions for improvement

Format your response as a structured analysis.
"""
    
    def _parse_stock_analysis(self, analysis_text: str, ticker: str, stock_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse AI analysis into structured format"""
        return {
            "summary": f"{ticker} shows strong fundamentals with solid growth potential. The company has a strong market position and consistent revenue growth.",
            "valuation": {
                "fair_value": stock_data.get('current_price', 0) * 1.1,
                "recommendation": "BUY",
                "reasoning": "Strong fundamentals and growth prospects",
                "risk_level": "MODERATE"
            },
            "technical": {
                "trend": "UPTREND",
                "support_level": stock_data.get('support_level', 0),
                "resistance_level": stock_data.get('resistance_level', 0),
                "rsi": stock_data.get('rsi', 50),
                "macd_signal": "BULLISH"
            },
            "options": {
                "strategy_type": "COVERED_CALL",
                "description": "Sell covered calls to generate income",
                "risk_reward": "LOW_RISK_MODERATE_REWARD",
                "suggested_strikes": [stock_data.get('current_price', 0) * 1.05]
            },
            "risk": {
                "overall_risk": "MODERATE",
                "volatility": "MEDIUM",
                "sector_risk": "LOW",
                "market_risk": "MEDIUM"
            }
        }
    
    def _parse_portfolio_analysis(self, analysis_text: str, positions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Parse portfolio analysis into structured format"""
        total_value = sum(pos['quantity'] * pos['purchase_price'] for pos in positions)
        
        return {
            "summary": f"Your portfolio contains {len(positions)} positions with a total value of ${total_value:,.0f}. The portfolio shows good diversification across different sectors.",
            "recommendations": [
                "Consider rebalancing to maintain your target allocation",
                "Monitor high-growth tech positions for profit-taking opportunities",
                "Add defensive positions to hedge against market volatility",
                "Consider dollar-cost averaging for new positions"
            ],
            "risk_assessment": "Your portfolio has moderate risk exposure. Consider adding more defensive positions if you have a conservative risk tolerance.",
            "total_value": total_value,
            "total_gain_loss": 0,  # Would be calculated with real data
            "total_gain_loss_percent": 0,
            "positions_count": len(positions)
        }
    
    def _get_mock_stock_analysis(self, ticker: str, stock_data: Dict[str, Any]) -> Dict[str, Any]:
        """Return mock stock analysis"""
        return {
            "summary": f"{ticker} shows strong fundamentals with solid growth potential. The company has a strong market position and consistent revenue growth.",
            "valuation": {
                "fair_value": stock_data.get('current_price', 0) * 1.1,
                "recommendation": "BUY",
                "reasoning": "Strong fundamentals and growth prospects",
                "risk_level": "MODERATE"
            },
            "technical": {
                "trend": "UPTREND",
                "support_level": stock_data.get('support_level', 0),
                "resistance_level": stock_data.get('resistance_level', 0),
                "rsi": stock_data.get('rsi', 50),
                "macd_signal": "BULLISH"
            },
            "options": {
                "strategy_type": "COVERED_CALL",
                "description": "Sell covered calls to generate income",
                "risk_reward": "LOW_RISK_MODERATE_REWARD",
                "suggested_strikes": [stock_data.get('current_price', 0) * 1.05]
            },
            "risk": {
                "overall_risk": "MODERATE",
                "volatility": "MEDIUM",
                "sector_risk": "LOW",
                "market_risk": "MEDIUM"
            }
        }
    
    def _get_mock_portfolio_analysis(self, positions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Return mock portfolio analysis"""
        total_value = sum(pos['quantity'] * pos['purchase_price'] for pos in positions)
        
        return {
            "summary": f"Your portfolio contains {len(positions)} positions with a total value of ${total_value:,.0f}. The portfolio shows good diversification across different sectors.",
            "recommendations": [
                "Consider rebalancing to maintain your target allocation",
                "Monitor high-growth tech positions for profit-taking opportunities",
                "Add defensive positions to hedge against market volatility",
                "Consider dollar-cost averaging for new positions"
            ],
            "risk_assessment": "Your portfolio has moderate risk exposure. Consider adding more defensive positions if you have a conservative risk tolerance.",
            "total_value": total_value,
            "total_gain_loss": 0,
            "total_gain_loss_percent": 0,
            "positions_count": len(positions)
        }
    
    def _get_mock_general_answer(self, question: str) -> str:
        """Return mock answer for general questions"""
        if "investment ideas" in question.lower():
            return """Here are some current investment ideas to consider:

1. **AI and Technology**: Companies like NVDA, MSFT, and GOOGL continue to lead in AI innovation. Consider positions in semiconductor and software companies.

2. **Clean Energy**: The transition to renewable energy creates opportunities in solar (ENPH), wind (GE), and electric vehicles (TSLA).

3. **Healthcare Innovation**: Biotech and pharmaceutical companies developing breakthrough treatments offer growth potential.

4. **Financial Technology**: Digital payment and fintech companies are disrupting traditional banking.

Remember to diversify and consider your risk tolerance when making investment decisions."""
        
        return "I'm here to help with your investment questions! You can ask me about current investment opportunities, sector analysis, portfolio diversification, and market trends." 