from fastmcp import FastMCP

mcp = FastMCP("TOMMY-MCP")

@mcp.tool
def add (a: int, b: int) -> int:
    return a + b

#generate the function which wil check the digit or number is a even of not

# @mcp.tool
# def search(l: list,num:int) -> int:
#
#     for i in l:
#         if i == num:
#             return num


if __name__ == "__main__":
    mcp.run(transport="streamable-http")