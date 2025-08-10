# Email Automation System

## Overview
This project implements a simplified backend signal processing pipeline that simulates the extraction, enrichment, and routing of email security signals in real time.  
It was built as part of a backend engineering take-home assignment to demonstrate skills in FastAPI development, MySQL integration, background job orchestration, and secure coding practices.

---

## Features
- **Signal Extraction**: `/ingest` endpoint accepts incoming email metadata in JSON format.
- **Validation & Storage**: Validates payloads and stores in a MySQL database.
- **Signal Processing**: Background job processes raw signals to extract additional insights.
- **Database Modeling**: Separate tables for raw and processed signals.
- **Security**: API key authentication and input sanitization.
- **Docker Support**: Fully containerized for easy setup.

---

## Project Structure
backend-assignment/
│
├── api/ # API route handlers
│ └── ingest.py
│
├── db/ # Database models and schemas
│ ├── database.py
│ ├── processed_signal_models.py
│ ├── schemas.py
│
├── services/ # Background jobs and processing logic
│ ├── background_processor.py
│ └── signal_utils.py
│
├── utils/ # Utility functions (security, etc.)
│ └── security.py
│
├── main.py # FastAPI entry point
├── requirements.txt # Python dependencies
├── Dockerfile # Docker build configuration
├── docker-compose.yml # Multi-container orchestration
├── .env.example # Environment variables template
├── schema.sql # MySQL table creation script
└── README.md # Project documentation

---

## Installation and Setup

### Prerequisites
- Python 3.10+
- MySQL 8+
- Docker & Docker Compose (optional for containerized setup)

---

### Local Setup
1. **Clone the repository**
   
   git clone https://github.com/shrutitac17/Email-Automation-System.git
   cd Email-Automation-System/backend-assignment
cp .env.example .env
pip install -r requirements.txt
mysql -u root -p < schema.sql
uvicorn main:app --reload
http://localhost:8000

Docker-setup
docker-compose up --build
http://localhost:8000
API Endpoints
Sample Request
{
    "sender": "test@example.com",
    "subject": "Security Alert",
    "timestamp": "2025-08-10T10:30:00Z",
    "links": ["http://malicious-link.com"]
}
Response
{
    "message": "Signal ingested successfully",
    "id": 1
}
Signal Processing
Triggered automatically upon new data insertion into the database.

Processing Steps:

Domain reputation lookup (mocked)

URL entropy calculation

Sender spoof detection

Results are stored in the processed_signals table.

Database Schema
Tables:

raw_signals

id (Primary Key)

sender (VARCHAR)

subject (VARCHAR)

timestamp (DATETIME)

links (JSON)

processed_signals

id (Primary Key)

raw_signal_id (Foreign Key → raw_signals.id)

domain_reputation (VARCHAR)

url_entropy (FLOAT)

sender_spoofed (BOOLEAN)
ER Diagram:
erDiagram
    RAW_SIGNALS {
        int id PK
        varchar sender
        varchar subject
        datetime timestamp
        json links
    }
    PROCESSED_SIGNALS {
        int id PK
        int raw_signal_id FK
        varchar domain_reputation
        float url_entropy
        boolean sender_spoofed
    }
    RAW_SIGNALS ||--o{ PROCESSED_SIGNALS : contains
Environment Variables
# Database
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=email_signals

# Security
API_KEY=your_api_key_here
MySQL Schema
schema.sql
CREATE DATABASE IF NOT EXISTS email_signals;

USE email_signals;

CREATE TABLE raw_signals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sender VARCHAR(255) NOT NULL,
    subject VARCHAR(255) NOT NULL,
    timestamp DATETIME NOT NULL,
    links JSON
);

CREATE TABLE processed_signals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    raw_signal_id INT NOT NULL,
    domain_reputation VARCHAR(50),
    url_entropy FLOAT,
    sender_spoofed BOOLEAN,
    FOREIGN KEY (raw_signal_id) REFERENCES raw_signals(id) ON DELETE CASCADE
);
Testing the API
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key_here" \
  -d '{
    "sender": "test@example.com",
    "subject": "Security Alert",
    "timestamp": "2025-08-10T10:30:00Z",
    "links": ["http://malicious-link.com"]
  }'
