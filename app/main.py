import time
import logging
import platform
from datetime import datetime, timezone
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from logging.handlers import RotatingFileHandler
import os
import psutil
from sqlmodel import SQLModel

from app.database.session import engine
from app.database import models
from app.routers import auth, products, users

# Create tables
SQLModel.metadata.create_all(engine)

# Configure logging
LOG_FILE = os.getenv("LOG_FILE", "app.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        RotatingFileHandler(
            LOG_FILE,
            maxBytes=10485760,
            backupCount=5
        ),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Initialize app
app = FastAPI(
    title="Product API",
    description="A RESTful API for product management",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start time for uptime tracking
start_time = time.time()


# Logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time_request = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time_request

    logger.info(
        f"{request.method} {request.url.path} - "
        f"Status: {response.status_code} - "
        f"Time: {process_time:.3f}s"
    )

    return response


# Include routers
app.include_router(
    auth.router,
    tags=["Authentication"]
)

app.include_router(
    products.router,
    prefix="/products",
    tags=["Products"]
)

app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)

# ============================================================
# PORTFOLIO HOMEPAGE
# ============================================================

PORTFOLIO_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KOSKEI KIPROP - Backend Portfolio</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f7f9;
            margin: 0;
            padding: 0;
            color: #2c3e50;
        }

        .container {
            max-width: 900px;
            margin: 50px auto;
            background: white;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0 5px 25px rgba(0, 0, 0, 0.08);
        }

        .header {
            text-align: center;
            padding-bottom: 25px;
            border-bottom: 2px solid #ecf0f1;
        }

        .header h1 {
            color: #2c3e50;
        }

        .header p {
            margin: 6px 0;
            color: #7f8c8d;
        }

        .admission {
            font-size: 1.2em;
            color: #2980b9;
            font-weight: bold;
        }

        .assignment {
            margin: 12px 0;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 8px;
            border-left: 4px solid #3498db;
        }

        .assignment a {
            color: #0366d6;
            text-decoration: none;
            font-weight: 500;
        }

        .assignment a:hover {
            text-decoration: underline;
        }

        .badge {
            display: inline-block;
            background: #3498db;
            color: white;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.8em;
            margin-right: 10px;
        }

        .lesson-topic {
            color: #7f8c8d;
            font-size: 0.9em;
        }

        .api-links {
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #ecf0f1;
        }

        .api-links a {
            display: inline-block;
            margin: 5px;
            padding: 10px 18px;
            background: #3498db;
            color: white;
            text-decoration: none;
            border-radius: 6px;
        }

        .api-links a:hover {
            background: #2980b9;
        }

        .footer {
            margin-top: 30px;
            text-align: center;
            color: #95a5a6;
            font-size: 0.9em;
            border-top: 1px solid #ecf0f1;
            padding-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Backend Development Portfolio</h1>
            <h2>KOSKEI KIPROP</h2>
            <p class="admission">C027-01-1885/2023</p>
            <p>koske.kiprop23@students.dkut.ac.ke</p>
        </div>

        <h2>Unit Assignments</h2>

        <div class="assignment">
            <a href="#">
                <span class="badge">lab 1</span>
                <span class="lesson-topic">Lesson Topic 1</span>
            </a>
        </div>

        <div class="assignment">
            <a href="#">
                <span class="badge">
                 lab 2</span>
                <span class="lesson-topic">Lesson Topic 2</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/git-app">
                <span class="badge">lab 3</span>
                <span class="lesson-topic">https://github.com/koskei-sys/git-app</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/library-api">
                <span class="badge">lab 4</span>
                <span class="lesson-topic">https://github.com/koskei-sys/library-api</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskeikiprop23-cloud/Bookstore-api.git">
                <span class="badge">lab 5</span>
                <span class="lesson-topic">https://github.com/koskeikiprop23-cloud/Bookstore-api.git</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/product-api">
                <span class="badge">lab 6</span>
                <span class="lesson-topic">https://github.com/koskei-sys/product-api</span>
            </a>
        </div>

        <div class="assignment">
                    <a href="https://github.com/koskei-sys/healthtrack-api">
                        <span class="badge">lab 7</span>
                        <span class="lesson-topic">https://github.com/koskei-sys/healthtrack-api</span>
                    </a>
                </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/sendit-api">
                <span class="badge">lab 8</span>
                <span class="lesson-topic">https://github.com/koskei-sys/sendit-api</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/clinicguard-api">
                <span class="badge">lab 9</span>
                <span class="lesson-topic">https://github.com/koskei-sys/clinicguard-api</span>
            </a>
        </div>

        <div class="assignment">
            <a href="https://github.com/koskei-sys/product-api">
                <span class="badge">lab 10</span>
                <span class="lesson-topic">https://github.com/koskei-sys/product-api</span>
            </a>
        </div>

        <div class="api-links">
            <a href="/docs">API Documentation</a>
            <a href="/health">Health Check</a>
            <a href="/metrics">Metrics</a>
        </div>

        <div class="footer">
            Backend Development Unit Portfolio
            <br><br>
            koskei kiprop
            <br>
            C027-01-1885/2023
        </div>
    </div>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def portfolio():
    return PORTFOLIO_HTML


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": "1.0.0",
        "uptime": time.time() - start_time,
        "system": {
            "platform": platform.platform(),
            "python": platform.python_version()
        }
    }


# Metrics endpoint
@app.get("/metrics")
def get_metrics():
    return {
        "cpu_percent": psutil.cpu_percent(),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage("/").percent
    }