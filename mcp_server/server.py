"""
server.py — MCP server for AI Phishing Simulation Platform
Exposes phishing campaign tools to Claude Desktop via natural language
"""

import asyncio
import json
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from kali_bridge import KaliBridge
from campaigns.generator import CampaignGenerator
from campaigns.tracker import CampaignTracker

server = Server("phishing-sim")
bridge = KaliBridge()
tracker = CampaignTracker()


@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="launch_campaign",
            description="Launch a phishing simulation campaign against a target department",
            inputSchema={
                "type": "object",
                "properties": {
                    "department": {"type": "string", "description": "Target department"},
                    "template": {"type": "string", "description": "Phishing template type (e.g. password_reset, it_support)"},
                    "num_targets": {"type": "integer", "description": "Number of employees to target"},
                },
                "required": ["department", "template"]
            }
        ),
        Tool(
            name="get_campaign_results",
            description="Get results and statistics for the most recent phishing campaign",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="generate_awareness_report",
            description="Generate a security awareness training report based on campaign results",
            inputSchema={
                "type": "object",
                "properties": {
                    "period": {"type": "string", "description": "Reporting period (e.g. Q1 2026)"}
                }
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "launch_campaign":
        generator = CampaignGenerator()
        campaign = generator.create(
            department=arguments["department"],
            template=arguments.get("template", "it_support"),
            num_targets=arguments.get("num_targets", 10)
        )
        result = bridge.deploy_campaign(campaign)
        tracker.record(campaign, result)
        return [TextContent(type="text", text=f"Campaign launched: {campaign['name']}\n{result}")]

    elif name == "get_campaign_results":
        results = tracker.get_latest()
        return [TextContent(type="text", text=json.dumps(results, indent=2))]

    elif name == "generate_awareness_report":
        period = arguments.get("period", "Current Period")
        report = tracker.generate_report(period)
        return [TextContent(type="text", text=report)]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
