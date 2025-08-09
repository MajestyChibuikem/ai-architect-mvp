from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os

from floor_plan_generator import FloorPlanGenerator

app = FastAPI(title="AI Architect MVP", version="0.1.0")

# Mount static files
app.mount("/static", StaticFiles(directory="../frontend"), name="static")

class BuildingRequest(BaseModel):
    width: float
    length: float
    bedrooms: int
    bathrooms: int
    building_type: str = "residential"

class Room(BaseModel):
    name: str
    x: float
    y: float
    width: float
    height: float
    room_type: str

class FloorPlanResponse(BaseModel):
    rooms: List[Room]
    total_area: float
    svg_content: str

# Initialize the floor plan generator
generator = FloorPlanGenerator()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main HTML page"""
    try:
        with open("../frontend/index.html", "r") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>AI Architect MVP</h1><p>Frontend not found. Please create frontend/index.html</p>")

@app.post("/generate", response_model=FloorPlanResponse)
async def generate_floor_plan(request: BuildingRequest):
    """Generate a floor plan based on input parameters"""
    try:
        # Generate the floor plan
        rooms, svg_content = generator.generate_floor_plan(
            width=request.width,
            length=request.length,
            bedrooms=request.bedrooms,
            bathrooms=request.bathrooms
        )
        
        # Calculate total area
        total_area = request.width * request.length
        
        # Convert rooms to response format
        room_objects = [
            Room(
                name=room["name"],
                x=room["x"],
                y=room["y"],
                width=room["width"],
                height=room["height"],
                room_type=room["type"]
            ) for room in rooms
        ]
        
        return FloorPlanResponse(
            rooms=room_objects,
            total_area=total_area,
            svg_content=svg_content
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating floor plan: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "AI Architect MVP is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

