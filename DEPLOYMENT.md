# Deployment Guide

This guide explains how to deploy the Crop Price Prediction application.

## Prerequisites

1. Python 3.11.0 (or compatible version)
2. MongoDB database (local or cloud like MongoDB Atlas)
3. Git (for version control)

## Local Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Crop-Price-Prediction-Using-Random-Forest-main
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   cd src
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `env.example` to `.env` in the `src/` directory
   - Update `MONGO_URL` with your MongoDB connection string
   ```bash
   # Example for local MongoDB:
   MONGO_URL=mongodb://localhost:27017/crop_prediction
   
   # Example for MongoDB Atlas:
   MONGO_URL=mongodb+srv://username:password@cluster.mongodb.net/crop_prediction?retryWrites=true&w=majority
   ```

5. **Run the application**
   ```bash
   cd src
   python app.py
   ```
   The application will be available at `http://127.0.0.1:5000`

## Heroku Deployment

1. **Install Heroku CLI** (if not already installed)
   - Download from: https://devcenter.heroku.com/articles/heroku-cli

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create a new Heroku app**
   ```bash
   heroku create your-app-name
   ```

4. **Set up MongoDB**
   - Use MongoDB Atlas (free tier available) or Heroku addon
   - Get your MongoDB connection string

5. **Set environment variables on Heroku**
   ```bash
   heroku config:set MONGO_URL=your_mongodb_connection_string
   ```

6. **Deploy to Heroku**
   ```bash
   git add .
   git commit -m "Deploy application"
   git push heroku main
   ```

7. **Open your app**
   ```bash
   heroku open
   ```

## Other Deployment Platforms

### Railway
1. Connect your GitHub repository
2. Set `MONGO_URL` environment variable
3. Railway will automatically detect the Procfile and deploy

### Render
1. Create a new Web Service
2. Connect your repository
3. Set build command: `pip install -r src/requirements.txt`
4. Set start command: `gunicorn src.wsgi:app --bind 0.0.0.0:$PORT`
5. Set `MONGO_URL` environment variable

### DigitalOcean App Platform
1. Connect your repository
2. Set environment variables
3. Configure build and run commands similar to Render

## Health Check

After deployment, you can check the health endpoint:
```
https://your-app-url/health
```

This will return the status of all models and database connectivity.

## Troubleshooting

1. **Models not loading**: Ensure all `.pkl` files are in the `src/` directory
2. **MongoDB connection issues**: Verify your `MONGO_URL` is correct and accessible
3. **Port issues**: The app uses the `PORT` environment variable (set by hosting platform) or defaults to 5000

