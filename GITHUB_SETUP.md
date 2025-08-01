# GitHub Setup Guide for AI Financial Analyst Backend

This guide will help you push your backend code to GitHub with proper configuration and best practices.

## 🚀 Quick Setup Steps

### 1. Initialize Git Repository

```bash
# Navigate to backend directory
cd backend

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AI Financial Analyst Backend"
```

### 2. Create GitHub Repository

1. Go to [GitHub.com](https://github.com)
2. Click "New repository"
3. Name it: `ai-financial-analyst-backend`
4. Description: `FastAPI backend for AI-powered investment analysis platform`
5. Make it **Public** (or Private if you prefer)
6. **Don't** initialize with README (we already have one)
7. Click "Create repository"

### 3. Connect and Push to GitHub

```bash
# Add remote origin (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/ai-financial-analyst-backend.git

# Push to main branch
git branch -M main
git push -u origin main
```

## 📁 Files Included in Repository

### Core Application Files
- `main.py` - FastAPI application entry point
- `requirements.txt` - Python dependencies
- `env_example.txt` - Environment variables template

### Models
- `models/portfolio.py` - Portfolio data models
- `models/stock.py` - Stock analysis models

### Services
- `services/polygon.py` - Polygon.io API integration
- `services/openai_api.py` - OpenAI GPT integration

### Routes
- `routes/portfolio.py` - Portfolio management endpoints
- `routes/analyze.py` - Stock analysis endpoints
- `routes/general.py` - General investment endpoints

### Documentation
- `README.md` - Comprehensive documentation
- `LICENSE` - MIT License

### Development & Deployment
- `.gitignore` - Git ignore rules
- `Dockerfile` - Docker containerization
- `docker-compose.yml` - Docker Compose configuration
- `.github/workflows/ci.yml` - GitHub Actions CI/CD

### Testing
- `tests/test_main.py` - Basic API tests

## 🔒 Security Considerations

### Environment Variables
The `.env` file is **excluded** from the repository to protect your API keys:

```bash
# Your .env file should contain:
POLYGON_API_KEY=your_actual_polygon_key_here
OPENAI_API_KEY=your_actual_openai_key_here
DATABASE_URL=your_database_url_here
```

### API Keys
- **Never commit API keys** to the repository
- Use environment variables for all sensitive data
- The `env_example.txt` file shows the required variables

## 🧪 Testing Your Repository

### Local Testing
```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Start server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### GitHub Actions
The repository includes a CI/CD pipeline that will:
- Run tests automatically
- Check code quality
- Build Docker image
- Validate dependencies

## 📊 Repository Features

### ✅ What's Included
- Complete FastAPI backend
- All API endpoints
- Comprehensive documentation
- Docker configuration
- GitHub Actions CI/CD
- Basic tests
- Security best practices

### ✅ What's Excluded
- `.env` file (API keys)
- `venv/` directory (virtual environment)
- `__pycache__/` files
- IDE-specific files
- Log files

## 🌐 Deployment Options

### Heroku
```bash
# Install Heroku CLI
# Create app
heroku create your-app-name

# Set environment variables
heroku config:set POLYGON_API_KEY=your_key
heroku config:set OPENAI_API_KEY=your_key

# Deploy
git push heroku main
```

### Docker
```bash
# Build image
docker build -t ai-financial-analyst-backend .

# Run container
docker run -p 8000:8000 ai-financial-analyst-backend
```

### Docker Compose
```bash
# Start with docker-compose
docker-compose up -d
```

## 📈 Monitoring and Analytics

### Health Check
- Endpoint: `GET /health`
- Returns: `{"status": "healthy", "service": "ai-financial-analyst-api"}`

### API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🔄 Continuous Integration

The GitHub Actions workflow will:
1. **Test**: Run all tests on push/PR
2. **Lint**: Check code quality
3. **Build**: Create Docker image
4. **Validate**: Ensure all dependencies work

## 📝 Contributing Guidelines

### Code Standards
- Follow PEP 8
- Use type hints
- Add docstrings
- Write tests for new features

### Pull Request Process
1. Fork the repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit PR

## 🆘 Troubleshooting

### Common Issues

**1. Import Errors**
```bash
# Make sure you're in the backend directory
cd backend

# Install dependencies
pip install -r requirements.txt
```

**2. API Key Issues**
```bash
# Check if .env file exists
ls -la .env

# Create .env file from example
cp env_example.txt .env
# Edit .env with your actual API keys
```

**3. Port Already in Use**
```bash
# Check what's using port 8000
netstat -ano | findstr :8000

# Kill the process or use different port
python -m uvicorn main:app --port 8001
```

## 🎯 Next Steps

1. **Set up environment variables** in your deployment platform
2. **Configure CI/CD** for automatic deployment
3. **Add more tests** for comprehensive coverage
4. **Monitor performance** and add logging
5. **Scale the application** as needed

## 📞 Support

- **Documentation**: Check `README.md`
- **API Docs**: Visit `/docs` when server is running
- **Issues**: Use GitHub Issues for bugs/features
- **Discussions**: Use GitHub Discussions for questions

---

**Happy Coding! 🚀** 