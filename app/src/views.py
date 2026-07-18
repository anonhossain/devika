from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Literal

# Import the orchestration layout functions from your local file
from whats_my_size import upper_body_size, lower_body_size

# Changed from FastAPI() to APIRouter() so main.py can include it smoothly
api = APIRouter()

# 1. Define the Pydantic model to structuralize and validate the incoming JSON body
class SizingRequest(BaseModel):
    height: float = Field(..., description="Height value (e.g., in cm or feet)")
    weight: float = Field(..., description="Weight value (e.g., in kg or lbs)")
    body_type: Literal["slim", "regular", "broad"] = Field(..., description="Customer body profile")
    fitting_style: Literal["fitted", "regular", "relaxed"] = Field(..., description="Desired garment fit")

# 2. Setup your endpoint to receive the JSON data via the request body
@api.post("/upper_body_size", response_model=dict, summary="Calculate upper body size based on customer profile", tags=["Sizing"])
async def get_upper_body_size(payload: SizingRequest):
    """
    Calculates upper body size based on incoming customer profile JSON metrics.
    Note: Changed to a POST endpoint to strictly comply with handling JSON payload request bodies.
    """
    result_size = upper_body_size(
        height=payload.height,
        weight=payload.weight,
        body_type=payload.body_type,
        fitting_style=payload.fitting_style
    )
    
    return {
        "status": "success",
        "message": "Upper body size calculated successfully",
        "input_received": payload.model_dump(),
        "calculated_size": result_size
    }

# Fixed missing '@' decorator here and changed to .post for JSON bodies
@api.post("/lower_body_size",response_model=dict, summary="Calculate lower body size based on customer profile", tags=["Sizing"])
async def get_lower_body_size(payload: SizingRequest):
    """
    Calculates lower body size based on incoming customer profile JSON metrics.
    """
    result_size = lower_body_size(
        height=payload.height,
        weight=payload.weight,
        body_type=payload.body_type,
        fitting_style=payload.fitting_style
    )
    
    return {
        "status": "success",
        "message": "Lower body size calculated successfully",
        "input_received": payload.model_dump(),
        "calculated_size": result_size
    }