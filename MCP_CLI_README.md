# Llama Privacy Agent - MCP/CLI Documentation

## Overview

The Llama Privacy Agent extends the llama-cookbook with Model Context Protocol (MCP) support and a Command Line Interface (CLI) to provide privacy-focused AI assistant capabilities.

## Features

- **Privacy-First Design**: Built-in privacy controls and PII filtering
- **MCP Server**: Exposes Llama models via Model Context Protocol for AI assistant integration
- **CLI Interface**: Command-line tools for text generation, content safety, and anonymization
- **Content Safety**: Automatic content moderation and safety checks
- **PII Detection**: Identify and handle personally identifiable information
- **Flexible Configuration**: Customizable privacy settings and model selection

## Installation

### Standard Installation

```bash
pip install -e .
```

### With MCP Support

```bash
pip install -e ".[mcp]"
```

## MCP (Model Context Protocol) Integration

### What is MCP?

MCP (Model Context Protocol) is a standardized protocol for connecting AI assistants to data sources and tools. The Llama Privacy Agent implements an MCP server that exposes Llama models as tools for privacy-focused AI interactions.

### Configuration

The MCP configuration is defined in `mcp.json`:

```json
{
  "mcpServers": {
    "llama-privacy-agent": {
      "command": "python",
      "args": ["-m", "llama_cookbook.mcp_server"],
      "env": {
        "LLAMA_MODEL_PATH": "${LLAMA_MODEL_PATH:-}",
        "PRIVACY_MODE": "enabled"
      }
    }
  }
}
```

### Starting the MCP Server

#### Using CLI:
```bash
llama-privacy-cli mcp-server
```

#### Using Python module:
```bash
python -m llama_cookbook.mcp_server
```

#### Using direct script:
```bash
llama-mcp-server
```

### MCP Capabilities

The Llama Privacy Agent MCP server provides:

1. **Tools**:
   - `generate_text`: Generate text with privacy filtering
   - `check_content_safety`: Validate content safety and detect PII
   - `anonymize_text`: Remove or mask PII in text

2. **Resources**:
   - `llama://models/available`: List available Llama models
   - `llama://config/privacy`: Current privacy configuration

3. **Prompts**:
   - `privacy_assistant`: Privacy-focused conversation template
   - `content_moderator`: Content moderation template

### Integrating with AI Assistants

To use the Llama Privacy Agent with MCP-compatible AI assistants (like Claude Desktop):

1. Add the MCP server configuration to your assistant's config file
2. Start the MCP server
3. The assistant can now use Llama models through the privacy agent

## CLI (Command Line Interface)

### Available Commands

#### 1. Generate Text

Generate text using Llama models with privacy filtering:

```bash
llama-privacy-cli generate "Write a story about AI" \
  --model llama-3.1-8b \
  --max-length 512 \
  --temperature 0.7
```

Options:
- `--model`: Specify model name (default: llama-3.1-8b)
- `--max-length`: Maximum output length (default: 512)
- `--temperature`: Sampling temperature (default: 0.7)
- `--no-privacy`: Disable privacy filtering

#### 2. Check Content Safety

Analyze content for safety and privacy concerns:

```bash
llama-privacy-cli check-safety "Content to analyze"
```

Options:
- `--no-pii-check`: Disable PII detection

#### 3. Anonymize Text

Remove or mask personally identifiable information:

```bash
llama-privacy-cli anonymize "John Smith lives at 123 Main St" \
  --strategy mask
```

Strategies:
- `redact`: Replace PII with [REDACTED]
- `mask`: Replace with asterisks (****)
- `substitute`: Replace with generic placeholders

#### 4. Show Information

Display agent configuration and capabilities:

```bash
llama-privacy-cli info
```

## Privacy Features

### Data Handling

- **Session-Only Retention**: Data is not persisted beyond the session
- **Local Processing**: All processing happens locally, no external API calls
- **User Consent**: Explicit user consent required for data processing
- **Opt-in Telemetry**: Telemetry collection requires explicit opt-in

### Privacy Mode

When privacy mode is enabled (default):
- Automatic PII detection and filtering
- Content safety checks
- Audit logging of sensitive operations
- Compliance with GDPR and CCPA

### Supported Privacy Features

- ✓ Content filtering
- ✓ PII detection and removal
- ✓ Safe content generation
- ✓ Audit logging
- ✓ GDPR compliance
- ✓ CCPA compliance

## Facebook AI App Configuration

The `.fbapp.json` file contains metadata for Facebook AI app integration:

```json
{
  "app": {
    "name": "Llama Privacy Agent",
    "type": "ai-assistant",
    "provider": "Meta",
    "privacy": {
      "mode": "privacy-first",
      "data_retention": "session-only",
      "data_processing": "local"
    }
  }
}
```

## Supported Models

The privacy agent supports all Llama model versions:

- Llama 2 (7B, 13B, 70B)
- Llama 3 (8B, 70B)
- Llama 3.1 (8B, 70B)
- Llama 3.2
- Llama 3.3
- Llama 4 (Scout, Maverick)

## Environment Variables

- `LLAMA_MODEL_PATH`: Path to Llama model files
- `PRIVACY_MODE`: Enable/disable privacy mode (default: enabled)

## Examples

### Example 1: Generate Privacy-Filtered Content

```bash
llama-privacy-cli generate "Explain how AI models work" \
  --max-length 1024 \
  --temperature 0.5
```

### Example 2: Check Content Before Publishing

```bash
llama-privacy-cli check-safety "$(cat article.txt)"
```

### Example 3: Anonymize Customer Data

```bash
llama-privacy-cli anonymize "Customer John Doe, email: john@example.com" \
  --strategy substitute
```

### Example 4: Run MCP Server for Claude Desktop

```bash
# Start the server
llama-privacy-cli mcp-server

# Configure in Claude Desktop's MCP settings
# Add the llama-privacy-agent from mcp.json
```

## Development

### Running Tests

```bash
pytest src/tests/
```

### Building from Source

```bash
pip install build
python -m build
```

## Troubleshooting

### MCP Server Not Starting

- Check Python version (>=3.8 required)
- Verify MCP dependencies: `pip install -e ".[mcp]"`
- Check logs for error messages

### Privacy Filtering Not Working

- Ensure PRIVACY_MODE environment variable is set to "enabled"
- Verify model is loaded correctly
- Check LLAMA_MODEL_PATH configuration

## Contributing

See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines on contributing to the Llama Privacy Agent.

## License

See [LICENSE](../LICENSE) for license information regarding Meta Llama models and the llama-cookbook.

## Support

- GitHub Issues: https://github.com/meta-llama/llama-cookbook/issues
- Documentation: https://github.com/meta-llama/llama-cookbook
- Llama Models: https://www.llama.com

## Compliance and Legal

This privacy agent is designed to help with privacy compliance but does not guarantee legal compliance. Organizations should:

1. Conduct their own privacy impact assessments
2. Consult with legal counsel regarding data privacy obligations
3. Implement additional safeguards as required by applicable laws
4. Maintain proper documentation and audit trails

## References

- [Model Context Protocol Specification](https://modelcontextprotocol.io/)
- [Meta Llama Models](https://www.llama.com)
- [Llama Cookbook](https://github.com/meta-llama/llama-cookbook)
