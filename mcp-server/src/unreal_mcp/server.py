# Copyright (c) 2025 GenOrca. All Rights Reserved.

from fastmcp import FastMCP
from unreal_mcp.core import send_unreal_action, ToolInputError
from typing import Annotated, Optional, List
from pydantic import Field

# Create a single MCP server with all tools
main_mcp = FastMCP(
    name="Unreal MCP Server",
    instructions="Main MCP server for Unreal Engine integration, providing categorized tools for utility, asset, actor, and material operations.",
    version="1.0.0"
)

# ============ UTILITY TOOLS ============
UTIL_ACTIONS_MODULE = "UnrealMCPython.util_actions"

@main_mcp.tool(
    name="get_output_log",
    description="Retrieves recent lines from the Unreal Engine output log. Supports filtering by keyword to find specific errors or warnings.",
    tags={"unreal", "log", "debug", "diagnostics"}
)
async def get_output_log(
    line_count: Annotated[int, Field(description="Number of recent log lines to retrieve.", ge=1, le=500)] = 50,
    keyword: Annotated[Optional[str], Field(description="Filter log lines containing this keyword (case-insensitive). e.g. 'Error', 'Warning', 'LogBlueprintUserMessages'.")] = None
) -> dict:
    """Retrieves recent lines from the Unreal Engine output log."""
    params = {"line_count": line_count}
    if keyword is not None:
        params["keyword"] = keyword
    return await send_unreal_action(UTIL_ACTIONS_MODULE, params)

# ============ ACTOR TOOLS ============
ACTOR_ACTIONS_MODULE = "UnrealMCPython.actor_actions"

@main_mcp.tool(
    name="spawn_from_object",
    description="Spawns an actor in the Unreal Engine scene from a specified asset path at a given location.",
    tags={"unreal", "actor", "spawn", "level-editing"}
)
async def spawn_from_object(
    asset_path: Annotated[str, Field(description="Path to the asset in the Content Browser (e.g., '/Game/Meshes/MyMesh.MyMesh').")],
    location: Annotated[List[float], Field(description="List of 3 floats representing the [X, Y, Z] coordinates for the actor's spawn position.")]
) -> dict:
    """Spawns an actor from an asset path."""
    params = {"asset_path": asset_path, "location": location}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="duplicate_selected",
    description="Duplicates all currently selected actors in the Unreal Engine editor and applies a specified offset to each new duplicate.",
    tags={"unreal", "actor", "duplicate", "selection", "level-editing"}
)
async def duplicate_selected(
    offset: Annotated[List[float], Field(description="List of 3 floats representing the [X, Y, Z] offset to apply to each duplicated actor.")]
) -> dict:
    """Duplicates selected actors with an offset."""
    params = {"offset": offset}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="select_all",
    description="Selects all actors in the current Unreal Engine level.",
    tags={"unreal", "actor", "selection", "level-editing"}
)
async def select_all() -> dict:
    """Selects all actors in the level."""
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="invert_selection",
    description="Inverts the current actor selection in the Unreal Engine level. Selected actors become deselected, and deselected actors become selected.",
    tags={"unreal", "actor", "selection", "level-editing"}
)
async def invert_selection() -> dict:
    """Inverts the current actor selection."""
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="delete_by_label",
    description="Deletes an actor with the specified label from the current Unreal Engine level.",
    tags={"unreal", "actor", "delete", "level-editing"}
)
async def delete_by_label(
    actor_label: Annotated[str, Field(description="The label of the actor to delete (as seen in the World Outliner).")]
) -> dict:
    """Deletes an actor by its label."""
    params = {"actor_label": actor_label}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="list_all_with_locations",
    description="Lists all actors in the current Unreal Engine level along with their world locations.",
    tags={"unreal", "actor", "list", "query", "location"}
)
async def list_all_with_locations() -> dict:
    """Lists all actors and their locations."""
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="spawn_from_class",
    description="Spawns an actor in the Unreal Engine scene from a specified class path (e.g., Blueprint or C++ class) at a given location and rotation.",
    tags={"unreal", "actor", "spawn", "class", "blueprint", "level-editing"}
)
async def spawn_from_class(
    class_path: Annotated[str, Field(description="Path to the actor class (e.g., '/Game/Blueprints/MyActorBP.MyActorBP_C', '/Script/Engine.StaticMeshActor').")],
    location: Annotated[List[float], Field(description="List of 3 floats for the [X, Y, Z] spawn position.")],
    rotation: Annotated[List[float], Field(description="Optional list of 3 floats for [Pitch, Yaw, Roll] spawn rotation. Defaults to [0,0,0].")]
) -> dict:
    """Spawns an actor from a class path with optional rotation."""
    params = {"class_path": class_path, "location": location, "rotation": rotation}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_all_details",
    description="Retrieves detailed information for all actors in the current Unreal Engine level, including label, class, transform, and bounds.",
    tags={"unreal", "actor", "list", "query", "details"}
)
async def get_all_details() -> dict:
    """Gets detailed information for all actors."""
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="set_transform",
    description="Sets the transform (location, rotation, and/or scale) of a specified actor in the Unreal Engine scene.",
    tags={"unreal", "actor", "transform", "location", "rotation", "scale", "level-editing"}
)
async def set_transform(
    actor_label: Annotated[str, Field(description="The label of the actor to modify.")],
    location: Annotated[List[float], Field(description="Optional new location [X, Y, Z].")] = None,
    rotation: Annotated[List[float], Field(description="Optional new rotation [Pitch, Yaw, Roll].")] = None,
    scale: Annotated[List[float], Field(description="Optional new scale [X, Y, Z].")] = None
) -> dict:
    """Sets the transform of an actor. At least one transform component must be provided."""
    if location is None and rotation is None and scale is None:
        raise ToolInputError("At least one of location, rotation, or scale must be provided.")
    params = {"actor_label": actor_label, "location": location, "rotation": rotation, "scale": scale}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_location",
    description="Sets the location of a specified actor in the Unreal Engine scene.",
    tags={"unreal", "actor", "location", "transform", "level-editing"}
)
async def set_location(
    actor_label: Annotated[str, Field(description="The label of the actor to modify.")],
    location: Annotated[List[float], Field(description="New location [X, Y, Z].")]
) -> dict:
    """Sets the location of an actor."""
    params = {"actor_label": actor_label, "location": location}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_rotation",
    description="Sets the rotation of a specified actor in the Unreal Engine scene.",
    tags={"unreal", "actor", "rotation", "transform", "level-editing"}
)
async def set_rotation(
    actor_label: Annotated[str, Field(description="The label of the actor to modify.")],
    rotation: Annotated[List[float], Field(description="New rotation [Pitch, Yaw, Roll].")]
) -> dict:
    """Sets the rotation of an actor."""
    params = {"actor_label": actor_label, "rotation": rotation}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_scale",
    description="Sets the scale of a specified actor in the Unreal Engine scene.",
    tags={"unreal", "actor", "scale", "transform", "level-editing"}
)
async def set_scale(
    actor_label: Annotated[str, Field(description="The label of the actor to modify.")],
    scale: Annotated[List[float], Field(description="New scale [X, Y, Z].")]
) -> dict:
    """Sets the scale of an actor."""
    params = {"actor_label": actor_label, "scale": scale}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="spawn_on_surface_raycast",
    description="Spawns an actor on a surface detected by a raycast in Unreal. Can spawn from an asset or class path, align to surface normal, apply a location offset, and ignore specified actors.",
    tags={"unreal", "actor", "spawn", "raycast", "surface", "level-editing"}
)
async def spawn_on_surface_raycast(
    asset_or_class_path: Annotated[str, Field(description="Path to the asset (e.g., '/Game/Meshes/MyMesh.MyMesh') or class (e.g., '/Script/Engine.PointLight') to spawn.")],
    ray_start: Annotated[List[float], Field(description="List of 3 floats for ray start location [X, Y, Z].")],
    ray_end: Annotated[List[float], Field(description="List of 3 floats for ray end location [X, Y, Z].")],
    is_class_path: Annotated[bool, Field(description="True if asset_or_class_path is a class path, False if it's an asset path.")] = True,
    desired_rotation: Annotated[List[float], Field(description="Optional list of 3 floats for desired actor rotation [Pitch, Yaw, Roll]. Defaults to [0,0,0].")] = None,
    location_offset: Annotated[List[float], Field(description="Optional list of 3 floats for location offset [X, Y, Z] from the hit point. Defaults to [0,0,0].")] = None,
    trace_channel: Annotated[str, Field(description="Trace channel for raycast (e.g., 'Visibility', 'Camera'). Defaults to 'Visibility'.")] = 'Visibility',
    actors_to_ignore_labels: Annotated[Optional[List[str]], Field(description="Optional list of actor labels to ignore during the raycast.")] = None,
) -> dict:
    """Spawns an actor on a surface via raycast."""
    actual_desired_rotation = desired_rotation if desired_rotation is not None else [0.0, 0.0, 0.0]
    actual_location_offset = location_offset if location_offset is not None else [0.0, 0.0, 0.0]
    params = {
        "asset_or_class_path": asset_or_class_path,
        "ray_start": ray_start,
        "ray_end": ray_end,
        "is_class_path": is_class_path,
        "desired_rotation": actual_desired_rotation,
        "location_offset": actual_location_offset,
        "trace_channel": trace_channel,
        "actors_to_ignore_labels": actors_to_ignore_labels
    }
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_in_view_frustum",
    description="Estimates and lists actors potentially visible within the active Unreal Engine editor viewport's frustum. This is an approximation.",
    tags={"unreal", "actor", "query", "visibility", "frustum", "camera"}
)
async def get_in_view_frustum() -> dict:
    """Gets actors estimated to be in the editor view frustum."""
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="get_property",
    description="Gets an Unreal Engine property value from an actor by its label. Uses get_editor_property() internally. Returns the property value serialized to JSON-safe types (vectors become [x,y,z], rotators become [pitch,yaw,roll], etc.).",
    tags={"unreal", "actor", "property", "query"}
)
async def get_property(
    actor_label: Annotated[str, Field(description="The label of the actor to query (as seen in the World Outliner).")],
    property_name: Annotated[str, Field(description="The UE property name to get (e.g., 'bHidden', 'RootComponent', 'ID').")]
) -> dict:
    """Gets a property value from an actor."""
    params = {"actor_label": actor_label, "property_name": property_name}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_property",
    description="Sets an Unreal Engine property value on an actor by its label. Uses set_editor_property() internally with Undo support. Automatically converts JSON types to UE types: str for FName/FString/FText, int/float for numeric, bool for boolean, list of 3 floats for FVector/FRotator, list of 4 floats for FLinearColor.",
    tags={"unreal", "actor", "property", "level-editing"}
)
async def set_property(
    actor_label: Annotated[str, Field(description="The label of the actor to modify (as seen in the World Outliner).")],
    property_name: Annotated[str, Field(description="The UE property name to set (e.g., 'bHidden', 'ID').")],
    value: Annotated[object, Field(description="The value to set. Accepts str, int, float, bool, list, or null. Lists of 3 floats map to FVector/FRotator, lists of 4 floats map to FLinearColor.")]
) -> dict:
    """Sets a property value on an actor."""
    params = {"actor_label": actor_label, "property_name": property_name, "value": value}
    return await send_unreal_action(ACTOR_ACTIONS_MODULE, params)

# ============ ASSET TOOLS ============
ASSET_ACTIONS_MODULE = "UnrealMCPython.asset_actions"

@main_mcp.tool(
    name="find",
    description="Finds Unreal Engine assets by name and/or type within the project's /Game directory. At least one of name or asset_type must be provided.",
    tags={"unreal", "asset", "search", "content-browser"}
)
async def find(
    name: Annotated[Optional[str], Field(description="Substring to match in asset names. Case-insensitive.", min_length=1)] = None,
    asset_type: Annotated[Optional[str], Field(description="Unreal class name of the asset type to filter by (e.g., 'StaticMesh', 'Blueprint').", min_length=1)] = None
) -> dict:
    """Finds Unreal Engine assets by name and/or type."""
    if name is None and asset_type is None:
        raise ToolInputError("At least one of 'name' or 'asset_type' must be provided.")
    params = {"name": name, "asset_type": asset_type}
    return await send_unreal_action(ASSET_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_static_mesh_details",
    description="Retrieves details for a static mesh asset, including its bounding box and dimensions.",
    tags={"unreal", "asset", "staticmesh", "details", "geometry"}
)
async def get_static_mesh_details(
    asset_path: Annotated[str, Field(description="Path to the static mesh asset (e.g., '/Game/Meshes/MyCube.MyCube').", min_length=1)]
) -> dict:
    """Retrieves details for a static mesh asset."""
    params = {"asset_path": asset_path}
    return await send_unreal_action(ASSET_ACTIONS_MODULE, params)

# ============ MATERIAL TOOLS ============
MATERIAL_ACTIONS_MODULE = "UnrealMCPython.material_actions"

@main_mcp.tool(
    name="create_expression",
    description="Creates a new expression node within a specified material asset.",
    tags={"unreal", "material", "shader", "graph", "editor"}
)
async def create_expression(
    material_path: Annotated[str, Field(description="Path to the parent material asset (e.g., /Game/Materials/MyBaseMaterial.MyBaseMaterial)")],
    expression_class_name: Annotated[str, Field(description="Class name of the expression to create (e.g., MaterialExpressionTextureSample, MaterialExpressionScalarParameter)")],
    node_pos_x: Annotated[int, Field(description="X position for the new node in the material editor graph.")] = 0,
    node_pos_y: Annotated[int, Field(description="Y position for the new node in the material editor graph.")] = 0
) -> dict:
    params = {
        "material_path": material_path,
        "expression_class_name": expression_class_name,
        "node_pos_x": node_pos_x,
        "node_pos_y": node_pos_y
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="connect_expressions",
    description="Connects two expression nodes within a material asset.",
    tags={"unreal", "material", "shader", "graph", "editor"}
)
async def connect_expressions(
    material_path: Annotated[str, Field(description="Path to the material asset.")],
    from_expression_identifier: Annotated[str, Field(description="Name (desc) or class of the source expression node.")],
    from_output_name: Annotated[str, Field(description="Name of the output pin on the source expression (e.g., \"R\", \"G\", \"B\", \"A\", or empty for default).")],
    to_expression_identifier: Annotated[str, Field(description="Name (desc) or class of the destination expression node.")],
    to_input_name: Annotated[str, Field(description="Name of the input pin on the destination expression (e.g., \"BaseColor\", \"UVs\", or empty for default).")],
    from_expression_class_name: Annotated[Optional[str], Field(description="Optional: Specific class name of the source expression if identifier is ambiguous.")] = None,
    to_expression_class_name: Annotated[Optional[str], Field(description="Optional: Specific class name of the destination expression if identifier is ambiguous.")] = None
) -> dict:
    params = {
        "material_path": material_path,
        "from_expression_identifier": from_expression_identifier,
        "from_output_name": from_output_name,
        "to_expression_identifier": to_expression_identifier,
        "to_input_name": to_input_name,
        "from_expression_class_name": from_expression_class_name,
        "to_expression_class_name": to_expression_class_name
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="recompile",
    description="Recompiles a material or material instance asset.",
    tags={"unreal", "material", "shader", "compile"}
)
async def recompile(
    material_path: Annotated[str, Field(description="Path to the material or material instance asset to recompile (e.g., /Game/Materials/MyMaterial.MyMaterial).")]
) -> dict:
    params = {"material_path": material_path}
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_mi_scalar_param",
    description="Gets the value of a scalar parameter from a material instance.",
    tags={"unreal", "material", "instance", "parameter", "scalar", "query"}
)
async def get_mi_scalar_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the scalar parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_mi_scalar_param",
    description="Sets the value of a scalar parameter in a material instance.",
    tags={"unreal", "material", "instance", "parameter", "scalar", "modify"}
)
async def set_mi_scalar_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the parameter.")],
    value: Annotated[float, Field(description="The float value to set for the scalar parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name,
        "value": value
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_mi_vector_param",
    description="Gets the value of a vector parameter from a material instance.",
    tags={"unreal", "material", "instance", "parameter", "vector", "query"}
)
async def get_mi_vector_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the vector parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_mi_vector_param",
    description="Sets the value of a vector parameter in a material instance.",
    tags={"unreal", "material", "instance", "parameter", "vector", "modify"}
)
async def set_mi_vector_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the parameter.")],
    value: Annotated[List[float], Field(description="The vector value [R, G, B, A] to set.", min_length=4, max_length=4)]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name,
        "value": value
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_mi_texture_param",
    description="Gets the texture asset assigned to a texture parameter in a material instance.",
    tags={"unreal", "material", "instance", "parameter", "texture", "query"}
)
async def get_mi_texture_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the texture parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_mi_texture_param",
    description="Sets or clears a texture asset for a texture parameter in a material instance.",
    tags={"unreal", "material", "instance", "parameter", "texture", "modify"}
)
async def set_mi_texture_param(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the parameter.")],
    texture_path: Annotated[Optional[str], Field(description="Path to the texture asset to set. Set to null or empty string to clear.")] = None
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name,
        "texture_path": texture_path
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_mi_static_switch",
    description="Gets the value of a static switch parameter from a material instance.",
    tags={"unreal", "material", "instance", "parameter", "static", "switch", "query"}
)
async def get_mi_static_switch(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the static switch parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="set_mi_static_switch",
    description="Sets the value of a static switch parameter in a material instance.",
    tags={"unreal", "material", "instance", "parameter", "static", "switch", "modify"}
)
async def set_mi_static_switch(
    instance_path: Annotated[str, Field(description="Path to the Material Instance Constant asset.")],
    parameter_name: Annotated[str, Field(description="Name of the parameter.")],
    value: Annotated[bool, Field(description="The boolean value to set for the static switch parameter.")]
) -> dict:
    params = {
        "instance_path": instance_path,
        "parameter_name": parameter_name,
        "value": value
    }
    return await send_unreal_action(MATERIAL_ACTIONS_MODULE, params)

# ============ EDITOR TOOLS ============
EDITOR_ACTIONS_MODULE = "UnrealMCPython.editor_actions"

@main_mcp.tool(
    name="get_selected_assets",
    description="Gets the set of currently selected assets.",
    tags={"unreal", "editor", "asset", "selection", "assets"}
)
async def get_selected_assets() -> dict:
    """Gets the set of currently selected assets."""
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="replace_mtl_on_selected",
    description="Replaces a specified material with a new material on all mesh components of the currently selected actors.",
    tags={"unreal", "editor", "actor", "material", "replace", "selected"}
)
async def replace_mtl_on_selected(
    material_to_be_replaced_path: str,
    new_material_path: str
) -> dict:
    """Replaces materials on mesh components of selected actors."""
    params = {
        "material_to_be_replaced_path": material_to_be_replaced_path,
        "new_material_path": new_material_path
    }
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="replace_mtl_on_specified",
    description="Replaces a specified material with a new material on all mesh components of actors specified by their paths.",
    tags={"unreal", "editor", "actor", "material", "replace", "specified"}
)
async def replace_mtl_on_specified(
    actor_paths: List[str],
    material_to_be_replaced_path: str,
    new_material_path: str
) -> dict:
    """Replaces materials on mesh components of specified actors."""
    params = {
        "actor_paths": actor_paths,
        "material_to_be_replaced_path": material_to_be_replaced_path,
        "new_material_path": new_material_path
    }
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="replace_mesh_on_selected",
    description="Replaces a specified static mesh with a new static mesh on all static mesh components of the currently selected actors.",
    tags={"unreal", "editor", "actor", "mesh", "staticmesh", "replace", "selected"}
)
async def replace_mesh_on_selected(
    mesh_to_be_replaced_path: str,
    new_mesh_path: str
) -> dict:
    """Replaces static meshes on components of selected actors."""
    params = {
        "mesh_to_be_replaced_path": mesh_to_be_replaced_path,
        "new_mesh_path": new_mesh_path
    }
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="replace_mesh_on_specified2",
    description="Replaces a specified static mesh with a new static mesh on all static mesh components of actors specified by their paths.",
    tags={"unreal", "editor", "actor", "mesh", "staticmesh", "replace", "specified"}
)
async def replace_mesh_on_specified2(
    actor_paths: List[str],
    mesh_to_be_replaced_path: str,
    new_mesh_path: str
) -> dict:
    """Replaces static meshes on components of specified actors."""
    params = {
        "actor_paths": actor_paths,
        "mesh_to_be_replaced_path": mesh_to_be_replaced_path,
        "new_mesh_path": new_mesh_path
    }
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="replace_selected_with_bp",
    description="Replaces the currently selected actors with new actors spawned from a specified Blueprint asset path.",
    tags={"unreal", "editor", "actor", "blueprint", "replace", "spawn", "selected"}
)
async def replace_selected_with_bp(
    blueprint_asset_path: str
) -> dict:
    """Replaces selected actors with instances of a Blueprint."""
    params = {
        "blueprint_asset_path": blueprint_asset_path
    }
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, params)

@main_mcp.tool(
    name="get_selected_bp_nodes",
    description="Gets information about currently selected blueprint nodes in the editor.",
    tags={"unreal", "editor", "blueprint", "selection", "nodes"}
)
async def get_selected_bp_nodes() -> dict:
    """Gets information about currently selected blueprint nodes in the editor."""
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, {})

@main_mcp.tool(
    name="get_selected_bp_node_infos",
    description="Gets detailed info (including pin connections) about currently selected blueprint nodes for LLM/external tools.",
    tags={"unreal", "editor", "blueprint", "selection", "nodes", "connections", "llm"}
)
async def get_selected_bp_node_infos() -> dict:
    """Gets detailed info (including pin connections) about currently selected blueprint nodes for LLM/external tools."""
    return await send_unreal_action(EDITOR_ACTIONS_MODULE, {})

def run_server():
    """Entry point function for the Unreal MCP Server"""
    main_mcp.run(transport="stdio")

if __name__ == "__main__":
    # Explicitly set transport to "stdio" for testing local inter-process communication
    run_server()