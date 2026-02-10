# Copyright (c) 2025 GenOrca. All Rights Reserved.

# MCP Router for Utility Tools

from fastmcp import FastMCP
from pydantic import BaseModel, Field
from typing import Annotated, Optional
from unreal_mcp.core import send_unreal_action, ToolInputError

util_mcp = FastMCP(name="UtilityMCP", instructions="Utility tools for Unreal Engine logging and diagnostics.")

UTIL_ACTIONS_MODULE = "UnrealMCPython.util_actions"

def get_output_log_func(
    line_count: Annotated[int, Field(description="Number of recent log lines to retrieve.", ge=1, le=500)] = 50,
    keyword: Annotated[Optional[str], Field(description="Filter log lines containing this keyword (case-insensitive). e.g. 'Error', 'Warning', 'LogBlueprintUserMessages'.")] = None
) -> dict:
    """Retrieves recent lines from the Unreal Engine output log."""
    params = {"line_count": line_count}
    if keyword is not None:
        params["keyword"] = keyword
    return await send_unreal_action(UTIL_ACTIONS_MODULE, params)

# Register the tool
util_mcp.tool(
    name="get_output_log",
    description="Retrieves recent lines from the Unreal Engine output log. Supports filtering by keyword to find specific errors or warnings.",
    tags={"unreal", "log", "debug", "diagnostics"}
)(get_output_log_func)