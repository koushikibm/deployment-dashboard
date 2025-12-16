# Unified Deployment Tracking Dashboard

A centralized dashboard to track deployment changes across PMC, Jira, and Slack platforms for IBM Trusteer.

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   PMC API   │     │  Jira API   │     │  Slack API  │
└──────┬──────┘     └──────┬──────┘     └──────┬──────┘
       │                   │                   │
       └───────────────────┼───────────────────┘
                           │
                    ┌──────▼──────┐
                    │   FastAPI   │
                    │   Backend   │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Frontend   │
                    │  Dashboard  │
                    └─────────────┘
```

## Features

- ✅ **Unified View**: Single dashboard for all deployment changes
- ✅ **Multi-Platform**: Integrates PMC, Jira, and Slack
- ✅ **Real-time Updates**: Auto-refresh every 30 seconds
- ✅ **Advanced Filtering**: By snippet ID, origin, channel, platform, date
- ✅ **Alert Correlation**: Links deployments with system alerts
- ✅ **Search Functionality**: Search across all events
- ✅ **Statistics Dashboard**: Key metrics at a glance

## Technology Stack

**Backend:**
- Python 3.9+
- FastAPI (REST API)
- Requests (HTTP client)
- Pydantic (Data validation)

**Frontend:**
- HTML5
- CSS3 (IBM Design Language)
- Vanilla JavaScript
- Fetch API

## Prerequisites

- Python 3.9 or higher
- PMC API certificate and private key
- Jira API token
- Slack Bot token

## Installation

### 1. Clone/Download the project files

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your actual credentials:

```env
# PMC API Configuration
PMC_API_URL=https://pmc.trusteer.com/api
PMC_CERT_PATH=/path/to/your/certificate.crt
PMC_KEY_PATH=/path/to/your/private.key

# Jira API Configuration
JIRA_URL=https://jira.trusteer.com
JIRA_EMAIL=your.email@ibm.com
JIRA_API_TOKEN=your_jira_api_token_here

# Slack API Configuration
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
SLACK_DEPLOYMENTS_CHANNEL=C12345678
```

### 4. Get API Credentials

#### PMC Certificate:
```bash
# Open a ticket to PMC team requesting API access
# Subject: "API Access Request for Deployment Tracking Dashboard"
# They will provide you with certificate.crt and private.key files
```

#### Jira API Token:
1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Click "Create API token"
3. Name it "Deployment Dashboard"
4. Copy the token to your `.env` file

#### Slack Bot Token:
1. Go to https://api.slack.com/apps
2. Create a new app or use existing bot
3. Under "OAuth & Permissions", get the "Bot User OAuth Token"
4. Add scopes: `channels:history`, `channels:read`
5. Install to your workspace

## Running the Application

### 1. Start the Backend Server

```bash
python backend_api.py
```

The API will be available at: http://localhost:8000

**Test the API:**
```bash
# Check health
curl http://localhost:8000/

# Get deployments
curl http://localhost:8000/api/deployments

# Get stats
curl http://localhost:8000/api/stats
```

### 2. Open the Frontend Dashboard

Simply open `dashboard.html` in your web browser:

```bash
# macOS
open dashboard.html

# Linux
xdg-open dashboard.html

# Windows
start dashboard.html
```

Or drag and drop the file into your browser.

## API Endpoints

### GET /api/deployments
Get all deployment events

**Query Parameters:**
- `snippet_id` (optional): Filter by snippet ID
- `origin` (optional): Filter by origin
- `channel` (optional): Filter by channel (online/mobile)
- `platform` (optional): Filter by platform (pmc/jira/slack)
- `days` (default: 7): Number of days to look back

**Example:**
```bash
curl "http://localhost:8000/api/deployments?snippet_id=87654&days=7"
```

### GET /api/stats
Get deployment statistics

**Response:**
```json
{
  "deployments_today": 24,
  "active_alerts": 7,
  "origins_affected": 18,
  "rollbacks_7days": 2,
  "total_events_today": 45
}
```

### GET /api/alerts
Get currently active alerts

### GET /api/search
Search across all deployment events

**Query Parameters:**
- `query` (required): Search query
- `days` (default: 30): Days to search back

### GET /api/config
Check API configuration status

## Deployment to GitHub

### Quick Start: GitHub Pages (Recommended for Mockup)

Deploy the dashboard mockup to GitHub Pages for free hosting:

1. **Create GitHub Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Deployment Dashboard mockup"
   git remote add origin https://github.com/YOUR_USERNAME/deployment-dashboard.git
   git branch -M main
   git push -u origin main
   ```

2. **Enable GitHub Pages**
   - Go to repository **Settings** → **Pages**
   - Source: `main` branch, `/ (root)` folder
   - Your site: `https://YOUR_USERNAME.github.io/deployment-dashboard/`

3. **Access Your Dashboard**
   - The demo version will be available at the GitHub Pages URL
   - `index.html` automatically redirects to `dashboard-DEMO.html`

📖 **Full deployment guide**: See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

### What Gets Deployed

- ✅ **Dashboard DEMO** (`dashboard-DEMO.html`) - Static mockup with sample data
- ✅ **Dashboard PRODUCTION** (`dashboard-PRODUCTION.html`) - Requires backend API
- ✅ **Backend API** (`backend_api.py`) - Code only (not hosted on Pages)
- ❌ **Environment variables** (`.env`) - Never committed (see `.gitignore`)

### GitHub Actions

The repository includes a GitHub Actions workflow (`.github/workflows/deploy.yml`) that automatically deploys to GitHub Pages on every push to `main`.

## Deployment to Production

### Option 1: IBM Internal Server (Recommended)

As suggested by Liel Fridman, request a server from IBM IT:

1. Open IT ticket requesting server for deployment tracking dashboard
2. Mention Tamir Meir's setup as reference
3. Request:
   - Ubuntu 20.04+ server
   - Python 3.9+
   - Nginx for reverse proxy
   - SSL certificate

### Option 2: Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend_api.py .
COPY .env .

EXPOSE 8000

CMD ["uvicorn", "backend_api:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:

```bash
docker build -t deployment-dashboard .
docker run -p 8000:8000 deployment-dashboard
```

### Production Configuration

#### Nginx Configuration

```nginx
server {
    listen 80;
    server_name deployments.trusteer.com;

    location /api/ {
        proxy_pass http://localhost:8000/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        root /var/www/dashboard;
        index dashboard.html;
    }
}
```

## Development

### Adding New Data Sources

1. Create a new integration class in `backend_api.py`:

```python
class NewSourceIntegration:
    def __init__(self):
        self.api_url = os.getenv('NEW_SOURCE_URL')
    
    def get_events(self) -> List[DeploymentEvent]:
        # Implement API calls here
        pass
```

2. Initialize in the main section:

```python
new_source = NewSourceIntegration()
```

3. Add to the `/api/deployments` endpoint:

```python
if not platform or platform == 'newsource':
    all_events.extend(new_source.get_events())
```

### Testing

```bash
# Install dev dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest test_api.py
```

## Troubleshooting

### Backend won't start
- Check Python version: `python --version` (should be 3.9+)
- Verify dependencies: `pip list`
- Check port 8000 is available: `lsof -i :8000`

### Frontend shows "Connection Error"
- Ensure backend is running on http://localhost:8000
- Check browser console for CORS errors
- Verify API_BASE_URL in dashboard.html matches your backend

### No data showing
- Check API credentials in `.env`
- Verify certificate paths are correct
- Test API endpoints directly with curl
- Check backend logs for errors

### PMC API not working
- Verify certificate is valid: `openssl x509 -in certificate.crt -text`
- Check certificate permissions
- Ensure PMC API URL is correct

## Monitoring

Add logging to track API usage:

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/api/deployments")
async def get_deployments(...):
    logger.info(f"Fetching deployments with filters: {filters}")
    # ... rest of code
```

## Future Enhancements

- [ ] Database integration (PostgreSQL) for historical data
- [ ] User authentication and role-based access
- [ ] Email/Slack notifications for critical deployments
- [ ] Advanced analytics and trend visualization
- [ ] Export functionality (CSV, PDF reports)
- [ ] Mobile app version
- [ ] Integration with Trustboard alerts
- [ ] Automated rollback recommendations

## Support

For issues or questions:
- Open a CSP ticket: TS020841169
- Contact: Koushik Hathwar (koushik.hathwar@ibm.com)
- Team: IBM Trusteer Enterprise Support

## License

IBM Internal Use Only

## Contributors

- Koushik Hathwar KS - Initial development
- Noam Nussbaum - Technical guidance
- Liel Fridman - PMC API consultation

## Acknowledgments

Special thanks to:
- Tal Peled (Manager) for project approval
- Liel Fridman (PMC Technical Leader) for API guidance
- Enterprise Support Team for feedback and testing
