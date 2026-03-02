import asyncio

from mcp import ClientSession

from mcp.client.streamable_http import streamable_http_client

async def main():
    url = "http://127.0.0.1:8000/mcp"
    async with streamable_http_client(url) as (read,write,get_session_id):
        async with ClientSession(read,write) as session:
            print("Before Initialize",get_session_id())

            await session.initialize()

            sid = get_session_id()

            print("After Initialize",sid)

            result = await session.call_tool("search",{"l":[1,2,3,4,5],"num":1})

            print("Server Result is ",result)


if __name__ == "__main__":
    asyncio.run(main())