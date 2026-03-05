import asyncio
import argparse
import sys
import json
from mcp import ClientSession
from mcp.client.sse import sse_client

async def initialize_session(session):
    """初始化 MCP 会话"""
    print("\n--- Initializing Session ---")
    await session.initialize()
    print("Session initialized successfully.")

async def list_and_display_tools(session):
    """获取并显示所有可用工具"""
    print("\n--- Listing Tools ---")
    tools_result = await session.list_tools()
    tools = tools_result.tools
    print(f"Found {len(tools)} tools:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")
    return tools

async def test_single_tool(session, tool):
    """测试单个工具的调用"""
    print(f"\n>> Testing tool: {tool.name}")
    print(f"   Description: {tool.description}")
    if tool.inputSchema:
        properties = tool.inputSchema.get('properties', {})
        print(f"   Input Schema: {json.dumps(properties, indent=7)}")
    
    # 使用空参数进行测试，以验证往返交互
    arguments = {}
    print(f"   Request: call_tool(name='{tool.name}', arguments={arguments})")
    
    try:
        result = await session.call_tool(tool.name, arguments=arguments)
        print(f"   Response (Success):")
        for content in result.content:
            if hasattr(content, 'text'):
                print(f"     Text: {content.text}")
            else:
                print(f"     Content: {content}")
    except Exception as e:
        print(f"   Response (Error/Expected): {str(e)}")

async def run_mcp_test(url: str, token: str = None):
    """主测试流程"""
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    print(f"Connecting to MCP server at: {url}")
    if token:
        print("Using provided authentication token.")
    
    try:
        async with sse_client(url, headers=headers) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await initialize_session(session)
                tools = await list_and_display_tools(session)
                
                print("\n--- Testing Tool Calls ---")
                for tool in tools:
                    await test_single_tool(session, tool)

    except Exception as e:
        print(f"\nError connecting to MCP server: {str(e)}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="MCP HTTP SSE Tool Tester")
    parser.add_argument("url", help="The SSE endpoint URL of the MCP server")
    parser.add_argument("token", nargs="?", help="Optional bearer token for authentication")
    
    args = parser.parse_args()
    
    try:
        asyncio.run(run_mcp_test(args.url, args.token))
    except KeyboardInterrupt:
        print("\nTest interrupted by user.")
    except Exception as e:
        print(f"\nUnexpected error: {e}")

if __name__ == "__main__":
    main()
