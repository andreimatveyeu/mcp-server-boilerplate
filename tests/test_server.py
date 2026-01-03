#!/usr/bin/env python3
"""Test suite for the MCP server."""

import requests
import json
import re
import pytest

BASE_URL = "http://127.0.0.1:4900/mcp"
TOKEN = "secret123"


@pytest.fixture
def session():
    """Create a requests session with proper headers."""
    s = requests.Session()
    s.headers.update({
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    })
    return s


def parse_sse_response(text):
    """Parse SSE response to extract JSON data."""
    match = re.search(r'data: (.+)', text)
    if match:
        return json.loads(match.group(1))
    return text


def send_request(session, method, params=None, request_id=1):
    """Send a JSON-RPC request to the MCP server."""
    payload = {
        "jsonrpc": "2.0",
        "id": request_id,
        "method": method
    }
    if params:
        payload["params"] = params
    
    response = session.post(BASE_URL, json=payload)
    
    if response.status_code == 200:
        parsed = parse_sse_response(response.text)
        return response, parsed
    
    return response, None


def test_initialize(session):
    """Test server initialization."""
    response, result = send_request(session, "initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {
            "name": "test-client",
            "version": "1.0.0"
        }
    }, 1)
    
    assert response.status_code == 200
    assert result["jsonrpc"] == "2.0"
    assert result["id"] == 1
    assert "result" in result
    assert result["result"]["serverInfo"]["name"] == "Calculator"


def test_list_tools(session):
    """Test listing available tools."""
    # Initialize first
    send_request(session, "initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "1.0.0"}
    }, 1)
    
    # List tools
    response, result = send_request(session, "tools/list", {}, 2)
    
    assert response.status_code == 200
    assert "result" in result
    assert "tools" in result["result"]
    assert len(result["result"]["tools"]) == 1
    assert result["result"]["tools"][0]["name"] == "add"


def test_add_tool_simple(session):
    """Test the add tool with simple values (5 + 3)."""
    # Initialize first
    send_request(session, "initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "1.0.0"}
    }, 1)
    
    # Call add tool
    response, result = send_request(session, "tools/call", {
        "name": "add",
        "arguments": {"a": 5, "b": 3}
    }, 3)
    
    assert response.status_code == 200
    assert result["result"]["structuredContent"]["result"] == 8
    assert result["result"]["isError"] is False


def test_add_tool_large_numbers(session):
    """Test the add tool with large numbers (100 + 200)."""
    # Initialize first
    send_request(session, "initialize", {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test-client", "version": "1.0.0"}
    }, 1)
    
    # Call add tool
    response, result = send_request(session, "tools/call", {
        "name": "add",
        "arguments": {"a": 100, "b": 200}
    }, 4)
    
    assert response.status_code == 200
    assert result["result"]["structuredContent"]["result"] == 300
    assert result["result"]["isError"] is False


def test_invalid_token():
    """Test authentication with invalid token."""
    bad_session = requests.Session()
    bad_session.headers.update({
        "Authorization": "Bearer wrong-token",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    })
    
    response = bad_session.post(BASE_URL, json={
        "jsonrpc": "2.0",
        "id": 5,
        "method": "tools/list"
    })
    
    assert response.status_code == 401
    assert "invalid_token" in response.text
