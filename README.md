# AI Financial Analyst Backend

A FastAPI-based backend for the AI Financial Analyst platform, providing comprehensive investment analysis and portfolio management capabilities.

## Features

- **Portfolio Analysis**: Upload CSV files and get AI-powered portfolio insights
- **Stock Analysis**: Real-time stock data and AI-generated analysis
- **Market Insights**: Current market trends and sector analysis
- **Investment Strategies**: Personalized investment recommendations
- **Risk Assessment**: Comprehensive risk analysis and management

## Tech Stack

- **Framework**: FastAPI
- **Language**: Python 3.8+
- **Data Processing**: Pandas
- **AI Integration**: OpenAI GPT-4
- **Market Data**: Polygon.io API
- **Validation**: Pydantic
- **Server**: Uvicorn

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── env_example.txt        # Environment variables template
├── models/                # Pydantic data models
│   ├── __init__.py
│   ├── portfolio.py       # Portfolio data models
│   └── stock.py          # Stock analysis models
├── services/              # Business logic services
│   ├── __init__.py
│   ├── polygon.py        # Polygon.io API integration
│   └── openai_api.py     # OpenAI GPT integration
├── routes/                # API endpoints
│   ├── __init__.py
│   ├── portfolio.py      # Portfolio management endpoints
│   ├── analyze.py        # Stock analysis endpoints
│   └── general.py        # General investment endpoints
└── README.md             # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   ```bash
   # Copy the example file
   cp env_example.txt .env
   
   # Edit .env with your API keys
   # POLYGON_API_KEY=your_polygon_api_key_here
   # OPENAI_API_KEY=your_openai_api_key_here
   ```

## Running the Backend

### Development Mode

```bash
# Start the development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
# Build and run
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Portfolio Management

- `POST /api/upload-portfolio` - Upload and analyze portfolio CSV
- `POST /api/analyze-portfolio` - Analyze portfolio from JSON data
- `GET /api/portfolio-summary` - Get portfolio summary

### Stock Analysis

- `POST /api/analyze-stock` - Analyze specific stock ticker
- `GET /api/analyze-stock?ticker=AAPL` - Analyze stock (GET method)
- `GET /api/stock-data/{symbol}` - Get basic stock data
- `GET /api/stock-price/{symbol}` - Get current stock price
- `GET /api/stock-history/{symbol}` - Get historical price data

### General Investment

- `POST /api/ask-general` - Answer general investment questions
- `GET /api/market-insights` - Get current market insights
- `GET /api/investment-strategies` - Get investment strategies
- `GET /api/risk-assessment` - Get market risk assessment
- `GET /api/sector-analysis` - Get detailed sector analysis

## API Documentation

Once the server is running, you can access:

- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# API Keys
POLYGON_API_KEY=your_polygon_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Database (Optional)
DATABASE_URL=postgresql://user:password@localhost:5432/ai_financial_analyst

# Server Configuration
HOST=0.0.0.0
PORT=8000

# Environment
ENVIRONMENT=development
```

### API Keys Required

1. **Polygon.io API Key**: For real-time stock data
   - Sign up at https://polygon.io/
   - Get your API key from the dashboard

2. **OpenAI API Key**: For AI-powered analysis
   - Sign up at https://openai.com/
   - Get your API key from the platform

## Features in Detail

### Portfolio Analysis
- CSV upload with validation
- AI-powered portfolio insights
- Risk assessment and recommendations
- Diversification analysis

### Stock Analysis
- Real-time stock data from Polygon.io
- AI-generated valuation analysis
- Technical analysis with indicators
- Options strategy recommendations
- Risk assessment

### Market Insights
- Current market sentiment
- Sector performance analysis
- Investment strategy recommendations
- Risk assessment

## Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input data
- **500 Internal Server Error**: Server-side errors
- **Detailed error messages** for debugging

## Testing

### Manual Testing

1. **Health Check**:
   ```bash
   curl http://localhost:8000/health
   ```

2. **Stock Analysis**:
   ```bash
   curl -X POST "http://localhost:8000/api/analyze-stock" \
        -H "Content-Type: application/json" \
        -d '{"ticker": "AAPL"}'
   ```

3. **Portfolio Analysis**:
   ```bash
   curl -X POST "http://localhost:8000/api/analyze-portfolio" \
        -H "Content-Type: application/json" \
        -d '{"positions": [{"symbol": "AAPL", "quantity": 100, "purchase_price": 150.00}]}'
   ```

## Deployment

### Docker (Recommended)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Cloud Deployment

The backend can be deployed to:
- **Heroku**: Easy deployment with Procfile
- **AWS**: Using Elastic Beanstalk or ECS
- **Google Cloud**: Using Cloud Run
- **Azure**: Using App Service

## Security

- **CORS Configuration**: Configured for frontend communication
- **Input Validation**: All inputs validated with Pydantic
- **Error Handling**: Secure error responses
- **API Key Management**: Environment variable based

## Contributing

1. Follow PEP 8 coding standards
2. Add type hints to all functions
3. Include docstrings for all functions
4. Test all endpoints before committing
5. Update documentation as needed

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
1. Check the API documentation at `/docs`
2. Review the error logs
3. Verify API keys are correctly configured
4. Test with the provided examples 