# Backend Assignment – Signal Processing Pipeline

##  Overview

This FastAPI-based application ingests email metadata, stores it in a MySQL database, and runs a background job that enriches the signals (domain reputation, spoof detection, entropy analysis).

---

##  Tech Stack

- FastAPI
- MySQL
- SQLAlchemy
- Docker
- Python 3.11

---

##  How to Run Locally with Docker

### 1. Clone the repo

```bash
git clone https://github.com/your-username/backend-assignment.git
cd backend-assignment
```

### 2. Add .env file

```env
API_KEY=your-secret-api-key
DATABASE_URL=mysql+pymysql://root:Root@db:3306/signal_db
```

### 3. Build and Run containers

```bash
docker-compose up --build
```

The API will be running at: http://localhost:8000/docs

---

## 📬 /ingest Endpoint

### Method: POST  
### URL: /ingest  
### Headers:  
```http
x-api-key: your-secret-api-key
```

### Payload:

```json
{
  "sender": "abc@gmail.com",
  "subject": "Hello",
  "links": ["http://gmail.com"]
}
```

---

##  Signal Enrichment

Background job enriches email with:
- Domain Reputation
- URL Entropy
- Spoofing detection

Results are stored in the `processed_signals` table.

---

##  DB Tables

- `email_metadata`
- `processed_signals`

---

##  Notes

- You must define `API_KEY` in your `.env` file
- All new raw emails will be picked up and processed every 10 seconds

---

##  Testing

You can test the API using:

```bash
curl -X POST http://localhost:8000/ingest \
  -H "x-api-key: your-secret-api-key" \
  -H "Content-Type: application/json" \
  -d '{"sender": "abc@gmail.com", "subject": "Test", "links": ["http://gmail.com"]}'
```

---

##  Optional: Kong Gateway & OpenAPI

You can configure Kong with the OpenAPI spec to manage routes and security (optional).

---



Shruti Tiwari
