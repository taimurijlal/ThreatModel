# SOC Agent - Cybersecurity Assistant

A collection of AI-powered cybersecurity tools for Security Operations Center (SOC) analysts using the Strands framework.

## Overview

This workspace contains three Python scripts that demonstrate the evolution of a SOC assistant agent:

- **Test1.py** - Basic Strands agent example
- **Test2.py** - SOC agent with security tools and command-line interface
- **Test3.py** - Enhanced SOC agent with AWS documentation access via MCP

## Features

### Security Tools
- **Hash Reputation Check** - Analyze file hashes against threat intelligence
- **IP Address Analysis** - Check IP addresses for threat indicators
- **Security Incident Creation** - Generate security incident tickets
- **Security Log Querying** - Search security logs and SIEM data

### AWS Integration
- **AWS Documentation Access** - Query AWS security documentation and best practices
- **Cross-platform Support** - Works on Windows, macOS, and Linux

## Installation

1. Install required dependencies:
```bash
pip install strands mcp
```

2. Ensure `uvx` is installed for MCP server access:
```bash
pip install uvx
```

## Usage

### Basic SOC Agent (Test2.py)
```bash
python Test2.py "Check hash d41d8cd98f00b204e9800998ecf8427e for malware"
python Test2.py "Analyze IP address 192.168.1.100 for threats"
python Test2.py "Create incident for suspicious network activity with high severity"
```

### Enhanced SOC Agent with AWS Documentation (Test3.py)
```bash
python Test3.py "What are AWS security best practices for EC2?"
python Test3.py "How do I configure AWS GuardDuty for threat detection?"
python Test3.py "I'm seeing unusual EC2 activity, what should I do?"
```

## Security Tools Reference

| Tool | Purpose | Example Usage |
|------|---------|---------------|
| `check_hash_reputation` | Analyze file hashes | "Check hash abc123 for threats" |
| `analyze_ip_address` | IP threat analysis | "Analyze IP 203.0.113.42" |
| `create_security_incident` | Create incident tickets | "Create high severity incident for malware detection" |
| `query_security_logs` | Search security logs | "Search logs for failed login attempts" |

## Architecture

The agents use:
- **Strands Framework** - AI agent orchestration
- **MCP (Model Context Protocol)** - AWS documentation integration
- **Custom Security Tools** - Threat intelligence and incident management

## Development Notes

- Mock implementations are used for demonstration
- Production deployments should integrate with real threat intelligence APIs
- AWS MCP client requires internet connectivity for documentation access
- All security tools follow defensive security principles

## Contributing

When extending the agents:
1. Follow the existing tool pattern with `@tool` decorator
2. Include comprehensive docstrings
3. Implement proper error handling
4. Test with various query types