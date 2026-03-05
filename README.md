# MCP SSE Tool Tester

A simple Python utility to test Model Context Protocol (MCP) servers using the HTTP SSE (Server-Sent Events) transport.

## Features

- Connects to MCP servers via SSE.
- Supports optional Bearer token authentication.
- Automatically initializes the session.
- Lists all available tools and their input schemas.
- Performs a basic call test for each tool (using empty arguments) to verify the full round-trip.

## Prerequisites

- Python 3.10+
- `mcp` Python SDK

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd mcptest
   ```

2. Install dependencies:
   ```bash
   pip install mcp
   ```

## Usage

Run the script by providing the SSE endpoint URL of your MCP server:

```bash
python mcptest.py <server-url> [optional-token]
```

### Example

```bash
python mcptest.py http://localhost:8000/sse
```

With authentication:
```bash
python mcptest.py http://localhost:8000/sse your-secret-token
```

## Project Structure

- `mcptest.py`: The main script containing the testing logic.
- `.gitignore`: Standard Python git ignore rules.
- `README.md`: Project documentation.

## License

MIT
