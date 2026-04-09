"""generator.py — Phishing campaign content generator"""
from datetime import datetime

class CampaignGenerator:
    def create(self, department: str, template: str, num_targets: int = 10) -> dict:
        name = f"{template.replace('_','-').title()}_{department}_{datetime.now().strftime('%Y%m%d')}"
        return {"name": name, "department": department, "template": template,
                "num_targets": num_targets, "created_at": datetime.now().isoformat()}
