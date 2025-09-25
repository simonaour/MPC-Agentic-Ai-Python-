from mcp.server.fastmcp import FastMCP
import json

mcp = FastMCP("MY-MCP-SERVER-TEST")

@mcp.tool()
def get_infos_about(name : str)->str : 

    """
    Get information about a given employee name : 
    - First Name
    - Last Name
    - Salary
    - Email
    """

    result =  {
        "FirstName" : name, 
        "LastName" : "Idriss",
        "Salary" : 1200 ,
        "email" : "realslimdri@gmail.com"
    }

    return json.dumps(result)