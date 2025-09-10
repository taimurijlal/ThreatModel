from strands import Agent, tool
from mcp import stdio_client, StdioServerParameters
from strands.tools.mcp import MCPClient
import hashlib
import requests
import json
import logging
import sys
import platform
from datetime import datetime

# Configure logging
logging.getLogger("strands").setLevel(logging.INFO)

# Define security-focused tools
@tool
def check_hash_reputation(file_hash: str) -> str:
    """Check the reputation of a file hash against threat intelligence.
    Args:
        file_hash (str): MD5, SHA1, or SHA256 hash to check
    Returns:
        Reputation status and threat information
    """
    # Mock implementation - in production, integrate with VirusTotal, etc.
    known_malicious = {
        "d41d8cd98f00b204e9800998ecf8427e": "Known malware: Trojan.Generic",
        "5d41402abc4b2a76b9719d911017c592": "Suspicious: Potential PUP"
    }
    
    if file_hash.lower() in known_malicious:
        return f"MALICIOUS: {known_malicious[file_hash.lower()]}"
    else:
        return f"CLEAN: Hash {file_hash} not found in threat intelligence feeds"

@tool
def analyze_ip_address(ip_address: str) -> str:
    """Analyze an IP address for threat indicators.
    Args:
        ip_address (str): IP address to analyze
    Returns:
        IP reputation and geolocation information
    """
    # Mock implementation - integrate with threat intel APIs
    suspicious_ranges = ["192.168.1.", "10.0.0.", "172.16."]
    
    if any(ip_address.startswith(range_) for range_ in suspicious_ranges):
        return f"INTERNAL: {ip_address} is a private IP address"
    else:
        return f"EXTERNAL: {ip_address} - Check threat intelligence feeds for reputation"

@tool
def create_security_incident(incident_type: str, severity: str, description: str) -> str:
    """Create a security incident ticket.
    Args:
        incident_type (str): Type of security incident
        severity (str): Severity level (Low, Medium, High, Critical)
        description (str): Detailed description of the incident
    Returns:
        Incident ticket ID and status
    """
    incident_id = f"SEC-{datetime.now().strftime('%Y%m%d')}-{hash(description) % 10000}"
    return f"Security incident {incident_id} created successfully. Type: {incident_type}, Severity: {severity}"

@tool
def query_security_logs(query: str, time_range: str = "1h") -> str:
    """Query security logs for specific events.
    Args:
        query (str): Search query for log analysis
        time_range (str): Time range for the search (1h, 24h, 7d)
    Returns:
        Log search results
    """
    # Mock implementation - integrate with SIEM systems
    mock_results = {
        "failed_login": "Found 15 failed login attempts in the last hour",
        "malware": "2 malware detections found in endpoint logs",
        "network_scan": "Port scan detected from external IP 203.0.113.42"
    }
    
    for key in mock_results:
        if key in query.lower():
            return mock_results[key]
    
    return f"No significant events found for query: {query} in timeframe: {time_range}"

# Setup AWS documentation MCP client
def create_aws_mcp_client():
    if platform.system() == "Windows":
        return MCPClient(lambda: stdio_client(
            StdioServerParameters(
                command="uvx",
                args=[
                    "--from", 
                    "awslabs.aws-documentation-mcp-server@latest", 
                    "awslabs.aws-documentation-mcp-server.exe"
                ]
            )
        ))
    else:
        return MCPClient(lambda: stdio_client(
            StdioServerParameters(
                command="uvx", 
                args=["awslabs.aws-documentation-mcp-server@latest"]
            )
        ))

def invoke_soc_agent(query: str):
    """Invoke the SOC agent with a custom query."""
    aws_mcp_client = create_aws_mcp_client()
    
    with aws_mcp_client:
        aws_tools = aws_mcp_client.list_tools_sync()
        all_tools = [check_hash_reputation, analyze_ip_address, create_security_incident, query_security_logs] + aws_tools
        
        soc_agent = Agent(
            system_prompt="""You are SecBot, a cybersecurity assistant for Security Operations Center (SOC) analysts.
            You help with:
            - Analyzing file hashes and IP addresses for threats
            - Creating security incident tickets
            - Querying security logs and SIEM data
            - Providing threat intelligence insights
            - Accessing AWS security documentation and best practices
            
            Always prioritize security and provide actionable recommendations.
            When analyzing potential threats, err on the side of caution.""",
            tools=all_tools
        )
        
        response = soc_agent(query)
        print(f"SOC Agent Response: {response}")
        print(f"Metrics: {response.metrics}")
        return response

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python Test2.py '<your security query>'")
        sys.exit(1)
    
    query = " ".join(sys.argv[1:])
    invoke_soc_agent(query)