import json
import asyncio
import sys
from typing import Dict, Any
from urllib.parse import urlparse
from google.adk.events.event import Event
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from app.schemas import EmailData, UrlAnalysis, PhishGuardState

async def url_inspector(node_input: PhishGuardState):
    """Kiểm tra URLs qua MCP Server security-tools"""
    
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["mcp_server/server.py"],
        env=None
    )
    
    results = []
    
    if not node_input.email or not node_input.email.urls:
        node_input.urls = UrlAnalysis(results=[])
        yield Event(output=node_input)
        return

    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                for url in node_input.email.urls:
                    url_result = {"url": url, "whois": {}, "typosquatting": {}, "heuristics": {}}
                    domain = urlparse(url).netloc.lower()
                    if not domain:
                        domain = url
                        
                    try:
                        resp = await session.call_tool("whois_lookup", arguments={"domain": domain})
                        url_result["whois"] = json.loads(resp.content[0].text)
                    except Exception as e:
                        url_result["whois"] = {"error": str(e)}
                        
                    try:
                        resp = await session.call_tool("typosquatting_check", arguments={"domain": domain})
                        url_result["typosquatting"] = json.loads(resp.content[0].text)
                    except Exception as e:
                        url_result["typosquatting"] = {"error": str(e)}
                        
                    try:
                        resp = await session.call_tool("url_heuristics", arguments={"url": url})
                        url_result["heuristics"] = json.loads(resp.content[0].text)
                    except Exception as e:
                        url_result["heuristics"] = {"error": str(e)}
                        
                    results.append(url_result)
    except Exception as e:
        print(f"MCP Server connection failed: {e}")
        
    node_input.urls = UrlAnalysis(results=results)
    yield Event(output=node_input)
