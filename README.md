# BDC Agent API

**Autonomous Digital Employee for Dealership Sales Development**

Complete lead management, contact tracking, and sales campaign automation for automotive dealerships.

## Features

- **Lead Management** - Automatic lead capture, qualification, and routing
- **Contact Management** - Full contact database with custom fields
- **Campaign Management** - Multi-channel sales campaigns with tracking
- **SMS/Call Integration** - Inbound/outbound messaging via GHL
- **Email Automation** - Automated follow-up and nurture sequences
- **Analytics & Reporting** - Real-time sales metrics and ROI tracking
- **Stripe Integration** - Payment processing for premium features

## Stack

- **Framework:** FastAPI (Python)
- **Database:** PostgreSQL
- **Cache:** Redis
- **Payments:** Stripe
- **Email:** SendGrid
- **Auth:** JWT

## Development

### Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Environment

```bash
cp .env.example .env
# Edit .env with your credentials
```

### Run Locally

```bash
uvicorn main:app --reload
```

API will be available at http://localhost:8000

## Deployment

### Railway

1. Connect GitHub repo
2. Railway auto-detects `Dockerfile` and deploys
3. Set environment variables in Railway dashboard
4. Auto-deploys on push to main

### Docker

```bash
docker build -t bdc-agent-api .
docker run -p 8000:8000 --env-file .env bdc-agent-api
```

## API Documentation

Once running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply
alembic upgrade head
```

## Testing

```bash
pytest tests/ -v
```

## Environment Variables

See `.env.example` for all available options.

## License

Proprietary - Neuralogic Group
