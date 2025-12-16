# Deployment Tracking Dashboard - Backend API
# Requirements: fastapi, uvicorn, requests, python-dotenv, sqlalchemy

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta
from typing import Optional, List
import requests
from pydantic import BaseModel
import os

app = FastAPI(title="Deployment Tracking API")

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# DATA MODELS
# ============================================================================

class DeploymentEvent(BaseModel):
    id: str
    timestamp: datetime
    event_type: str  # 'deployment', 'alert', 'config', 'rollback'
    title: str
    description: str
    snippet_id: Optional[str] = None
    origin: Optional[str] = None
    channel: Optional[str] = None  # 'online', 'mobile', 'both'
    platform: str  # 'pmc', 'jira', 'slack'
    severity: Optional[str] = None
    tags: List[str] = []
    metadata: dict = {}

class FilterParams(BaseModel):
    snippet_id: Optional[str] = None
    origin: Optional[str] = None
    channel: Optional[str] = None
    platform: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None

# ============================================================================
# API INTEGRATION CLASSES
# ============================================================================

class PMCIntegration:
    """Integration with PMC API"""
    
    def __init__(self):
        self.base_url = os.getenv('PMC_API_URL', 'https://pmc.trusteer.com/api')
        self.cert_path = os.getenv('PMC_CERT_PATH')
        self.key_path = os.getenv('PMC_KEY_PATH')
    
    def get_deployments(self, snippet_id: Optional[str] = None, 
                       start_date: Optional[datetime] = None) -> List[DeploymentEvent]:
        """Fetch deployment history from PMC"""
        
        # Example API call structure (adjust based on actual PMC API)
        try:
            headers = {'Content-Type': 'application/json'}
            
            # Use client certificate for authentication
            cert = (self.cert_path, self.key_path) if self.cert_path else None
            
            # Build query parameters
            params = {}
            if snippet_id:
                params['snippet_id'] = snippet_id
            if start_date:
                params['start_date'] = start_date.isoformat()
            
            # Make API request
            # response = requests.get(
            #     f"{self.base_url}/deployments",
            #     params=params,
            #     headers=headers,
            #     cert=cert,
            #     timeout=30
            # )
            # response.raise_for_status()
            # data = response.json()
            
            # For now, return mock data until you have real API access
            return self._get_mock_pmc_data()
            
        except Exception as e:
            print(f"PMC API Error: {str(e)}")
            return []
    
    def _get_mock_pmc_data(self) -> List[DeploymentEvent]:
        """Mock PMC data for testing"""
        return [
            DeploymentEvent(
                id="pmc_001",
                timestamp=datetime.now() - timedelta(hours=2),
                event_type="deployment",
                title="Pinpoint Detect v7.2.1 Deployed",
                description="Version update for online banking detection",
                snippet_id="87654",
                origin="pnc.com",
                channel="online",
                platform="pmc",
                tags=["online", "high-priority"]
            )
        ]


class JiraIntegration:
    """Integration with Jira API"""
    
    def __init__(self):
        self.base_url = os.getenv('JIRA_URL', 'https://jira.trusteer.com')
        self.api_token = os.getenv('JIRA_API_TOKEN')
        self.email = os.getenv('JIRA_EMAIL')
    
    def get_deployment_tickets(self, snippet_id: Optional[str] = None) -> List[DeploymentEvent]:
        """Fetch deployment-related Jira tickets"""
        
        try:
            # Build JQL query
            jql = 'project = PPDT AND labels = deployment'
            if snippet_id:
                jql += f' AND (description ~ "{snippet_id}" OR summary ~ "{snippet_id}")'
            
            # Make API request
            # response = requests.get(
            #     f"{self.base_url}/rest/api/3/search",
            #     params={'jql': jql, 'maxResults': 50},
            #     auth=(self.email, self.api_token),
            #     headers={'Content-Type': 'application/json'}
            # )
            # response.raise_for_status()
            # data = response.json()
            
            # For now, return mock data
            return self._get_mock_jira_data()
            
        except Exception as e:
            print(f"Jira API Error: {str(e)}")
            return []
    
    def _get_mock_jira_data(self) -> List[DeploymentEvent]:
        """Mock Jira data for testing"""
        return [
            DeploymentEvent(
                id="jira_001",
                timestamp=datetime.now() - timedelta(hours=5),
                event_type="config",
                title="Mobile SDK Configuration Update",
                description="iOS timeout configuration adjusted from 30s to 45s",
                snippet_id="45321",
                origin="anz.com.au",
                channel="mobile",
                platform="jira",
                tags=["mobile"],
                metadata={"ticket": "PPDT-8891"}
            )
        ]


class SlackIntegration:
    """Integration with Slack API"""
    
    def __init__(self):
        self.bot_token = os.getenv('SLACK_BOT_TOKEN')
        self.channel_id = os.getenv('SLACK_DEPLOYMENTS_CHANNEL', 'C12345678')
    
    def get_deployment_messages(self, start_date: Optional[datetime] = None) -> List[DeploymentEvent]:
        """Fetch deployment messages from Slack"""
        
        try:
            headers = {
                'Authorization': f'Bearer {self.bot_token}',
                'Content-Type': 'application/json'
            }
            
            # Build query parameters
            params = {
                'channel': self.channel_id,
                'limit': 100
            }
            
            if start_date:
                params['oldest'] = str(int(start_date.timestamp()))
            
            # Make API request
            # response = requests.get(
            #     'https://slack.com/api/conversations.history',
            #     params=params,
            #     headers=headers
            # )
            # response.raise_for_status()
            # data = response.json()
            
            # For now, return mock data
            return self._get_mock_slack_data()
            
        except Exception as e:
            print(f"Slack API Error: {str(e)}")
            return []
    
    def _get_mock_slack_data(self) -> List[DeploymentEvent]:
        """Mock Slack data for testing"""
        return [
            DeploymentEvent(
                id="slack_001",
                timestamp=datetime.now() - timedelta(hours=6),
                event_type="deployment",
                title="Trustboard Access Configuration",
                description="IP whitelisting updated for new security team members",
                origin="creditagricole.fr",
                channel="online",
                platform="slack",
                tags=["online"]
            )
        ]


# ============================================================================
# API ENDPOINTS
# ============================================================================

# Initialize integrations
pmc = PMCIntegration()
jira = JiraIntegration()
slack = SlackIntegration()

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "Deployment Tracking API",
        "version": "1.0.0"
    }

@app.get("/api/deployments", response_model=List[DeploymentEvent])
async def get_deployments(
    snippet_id: Optional[str] = Query(None, description="Filter by snippet ID"),
    origin: Optional[str] = Query(None, description="Filter by origin"),
    channel: Optional[str] = Query(None, description="Filter by channel (online/mobile)"),
    platform: Optional[str] = Query(None, description="Filter by platform (pmc/jira/slack)"),
    days: int = Query(7, description="Number of days to look back")
):
    """
    Get all deployment events from all platforms
    """
    
    start_date = datetime.now() - timedelta(days=days)
    all_events = []
    
    # Fetch from all sources
    if not platform or platform == 'pmc':
        all_events.extend(pmc.get_deployments(snippet_id, start_date))
    
    if not platform or platform == 'jira':
        all_events.extend(jira.get_deployment_tickets(snippet_id))
    
    if not platform or platform == 'slack':
        all_events.extend(slack.get_deployment_messages(start_date))
    
    # Apply filters
    filtered_events = all_events
    
    if origin:
        filtered_events = [e for e in filtered_events if e.origin and origin.lower() in e.origin.lower()]
    
    if channel:
        filtered_events = [e for e in filtered_events if e.channel == channel]
    
    # Sort by timestamp (newest first)
    filtered_events.sort(key=lambda x: x.timestamp, reverse=True)
    
    return filtered_events

@app.get("/api/stats")
async def get_stats():
    """
    Get deployment statistics
    """
    
    # Fetch recent deployments
    recent_events = await get_deployments(days=1)
    week_events = await get_deployments(days=7)
    
    # Calculate stats
    deployments_today = len([e for e in recent_events if e.event_type == 'deployment'])
    active_alerts = len([e for e in recent_events if e.event_type == 'alert'])
    rollbacks_week = len([e for e in week_events if e.event_type == 'rollback'])
    
    # Get unique origins affected
    origins = set(e.origin for e in recent_events if e.origin)
    
    return {
        "deployments_today": deployments_today,
        "active_alerts": active_alerts,
        "origins_affected": len(origins),
        "rollbacks_7days": rollbacks_week,
        "total_events_today": len(recent_events)
    }

@app.get("/api/alerts")
async def get_active_alerts():
    """
    Get currently active alerts
    """
    
    events = await get_deployments(days=1)
    alerts = [e for e in events if e.event_type == 'alert']
    
    return alerts[:10]  # Return top 10 most recent

@app.get("/api/search")
async def search_deployments(
    query: str = Query(..., description="Search query"),
    days: int = Query(30, description="Days to search back")
):
    """
    Search across all deployment events
    """
    
    all_events = await get_deployments(days=days)
    
    # Search in title, description, snippet_id, origin
    results = []
    query_lower = query.lower()
    
    for event in all_events:
        if (query_lower in event.title.lower() or
            query_lower in event.description.lower() or
            (event.snippet_id and query_lower in event.snippet_id.lower()) or
            (event.origin and query_lower in event.origin.lower())):
            results.append(event)
    
    return results

# ============================================================================
# CONFIGURATION ENDPOINT
# ============================================================================

@app.get("/api/config")
async def get_config():
    """
    Get API configuration status
    """
    
    return {
        "pmc": {
            "configured": bool(os.getenv('PMC_CERT_PATH')),
            "base_url": os.getenv('PMC_API_URL', 'Not configured')
        },
        "jira": {
            "configured": bool(os.getenv('JIRA_API_TOKEN')),
            "base_url": os.getenv('JIRA_URL', 'Not configured')
        },
        "slack": {
            "configured": bool(os.getenv('SLACK_BOT_TOKEN')),
            "channel": os.getenv('SLACK_DEPLOYMENTS_CHANNEL', 'Not configured')
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
