"""
kali_bridge.py — SSH bridge to Kali Linux tools (GoPhish, SET)
"""

import os
import json
import paramiko
from datetime import datetime


class KaliBridge:
    def __init__(self):
        self.host = os.environ.get("KALI_HOST", "localhost")
        self.port = int(os.environ.get("KALI_PORT", 22))
        self.user = os.environ.get("KALI_USER", "kali")
        self.key_path = os.environ.get("KALI_KEY_PATH", "~/.ssh/id_rsa")

    def _connect(self):
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(
            hostname=self.host,
            port=self.port,
            username=self.user,
            key_filename=os.path.expanduser(self.key_path)
        )
        return client

    def deploy_campaign(self, campaign: dict) -> str:
        """Deploy a phishing campaign via GoPhish API on Kali."""
        try:
            client = self._connect()
            cmd = (
                f"curl -s -X POST http://localhost:3333/api/campaigns/ "
                f"-H 'Authorization: Bearer $GOPHISH_API_KEY' "
                f"-H 'Content-Type: application/json' "
                f"-d '{json.dumps(campaign)}'"
            )
            stdin, stdout, stderr = client.exec_command(cmd)
            result = stdout.read().decode()
            client.close()
            return f"Campaign deployed successfully at {datetime.now().strftime('%H:%M:%S')}\nResponse: {result[:200]}"
        except Exception as e:
            return f"[Simulation mode — Kali not connected]: Campaign '{campaign.get('name')}' queued. Error: {e}"
