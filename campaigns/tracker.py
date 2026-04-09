"""tracker.py — Campaign results tracking"""
import json
from datetime import datetime
from pathlib import Path

STORE = Path(__file__).parent.parent / "reports" / "campaigns.json"

class CampaignTracker:
    def __init__(self):
        STORE.parent.mkdir(exist_ok=True)
        self.campaigns = json.loads(STORE.read_text()) if STORE.exists() else []

    def _save(self):
        STORE.write_text(json.dumps(self.campaigns, indent=2))

    def record(self, campaign: dict, result: str):
        campaign["result"] = result
        campaign["recorded_at"] = datetime.now().isoformat()
        self.campaigns.append(campaign)
        self._save()

    def get_latest(self) -> dict:
        return self.campaigns[-1] if self.campaigns else {"message": "No campaigns yet."}

    def generate_report(self, period: str) -> str:
        return f"PHISHING SIMULATION REPORT — {period}\nTotal campaigns: {len(self.campaigns)}"
