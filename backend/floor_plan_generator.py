import random
import svgwrite
from typing import List, Dict, Tuple
import math

class FloorPlanGenerator:
    def __init__(self):
        # Define room types and their typical size ranges (in square meters)
        self.room_types = {
            "living_room": {"min_area": 20, "max_area": 40, "aspect_ratio": (1.2, 2.0)},
            "kitchen": {"min_area": 10, "max_area": 20, "aspect_ratio": (1.0, 1.8)},
            "bedroom": {"min_area": 12, "max_area": 25, "aspect_ratio": (1.0, 1.6)},
            "bathroom": {"min_area": 4, "max_area": 8, "aspect_ratio": (1.0, 1.5)},
            "hallway": {"min_area": 3, "max_area": 8, "aspect_ratio": (2.0, 4.0)}
        }
        
        # Room colors for visualization
        self.room_colors = {
            "living_room": "#FFE4B5",
            "kitchen": "#98FB98", 
            "bedroom": "#E6E6FA",
            "bathroom": "#87CEEB",
            "hallway": "#F5F5DC"
        }

    def generate_floor_plan(self, width: float, length: float, bedrooms: int, bathrooms: int) -> Tuple[List[Dict], str]:
        """Generate a floor plan with the specified parameters"""
        
        # Create room list based on requirements
        rooms = []
        
        # Always include living room and kitchen
        rooms.append({"type": "living_room", "name": "Living Room"})
        rooms.append({"type": "kitchen", "name": "Kitchen"})
        
        # Add bedrooms
        for i in range(bedrooms):
            rooms.append({"type": "bedroom", "name": f"Bedroom {i+1}"})
        
        # Add bathrooms
        for i in range(bathrooms):
            rooms.append({"type": "bathroom", "name": f"Bathroom {i+1}"})
        
        # Add hallway if needed (for larger homes)
        total_area = width * length
        if total_area > 80 or len(rooms) > 4:
            rooms.append({"type": "hallway", "name": "Hallway"})
        
        # Generate room layouts
        positioned_rooms = self._position_rooms(rooms, width, length)
        
        # Generate SVG
        svg_content = self._generate_svg(positioned_rooms, width, length)
        
        return positioned_rooms, svg_content

    def _position_rooms(self, rooms: List[Dict], total_width: float, total_length: float) -> List[Dict]:
        """Position rooms within the building footprint using a simple grid-based approach"""
        positioned_rooms = []
        total_area = total_width * total_length
        
        # Calculate available area (accounting for walls and circulation)
        usable_area = total_area * 0.85  # 15% for walls and circulation
        
        # Assign areas to rooms based on their type and constraints
        room_areas = self._calculate_room_areas(rooms, usable_area)
        
        # Use a simple grid-based placement algorithm
        positioned_rooms = self._grid_placement(rooms, room_areas, total_width, total_length)
        
        return positioned_rooms

    def _calculate_room_areas(self, rooms: List[Dict], total_usable_area: float) -> Dict[str, float]:
        """Calculate area for each room based on type and total available area"""
        room_areas = {}
        
        # Calculate minimum required area
        min_total = sum(self.room_types[room["type"]]["min_area"] for room in rooms)
        
        if min_total > total_usable_area:
            # Scale down proportionally if we don't have enough space
            scale_factor = total_usable_area / min_total
            for room in rooms:
                room_id = f"{room['type']}_{room['name']}"
                room_areas[room_id] = self.room_types[room["type"]]["min_area"] * scale_factor
        else:
            # Distribute extra area proportionally
            extra_area = total_usable_area - min_total
            
            for room in rooms:
                room_id = f"{room['type']}_{room['name']}"
                base_area = self.room_types[room["type"]]["min_area"]
                max_area = self.room_types[room["type"]]["max_area"]
                
                # Give priority to living areas
                priority_multiplier = 2.0 if room["type"] in ["living_room", "kitchen"] else 1.0
                extra_allocation = (extra_area * priority_multiplier * base_area) / (min_total * len(rooms))
                
                final_area = min(base_area + extra_allocation, max_area)
                room_areas[room_id] = final_area
        
        return room_areas

    def _grid_placement(self, rooms: List[Dict], room_areas: Dict[str, float], total_width: float, total_length: float) -> List[Dict]:
        """Place rooms using a simple grid-based algorithm"""
        positioned_rooms = []
        
        # Create a simple 2x2 or 2x3 grid based on number of rooms
        if len(rooms) <= 4:
            grid_cols, grid_rows = 2, 2
        else:
            grid_cols, grid_rows = 2, 3
        
        cell_width = total_width / grid_cols
        cell_height = total_length / grid_rows
        
        # Sort rooms by area (largest first) for better placement
        sorted_rooms = sorted(rooms, key=lambda r: room_areas[f"{r['type']}_{r['name']}"], reverse=True)
        
        for i, room in enumerate(sorted_rooms):
            room_id = f"{room['type']}_{room['name']}"
            area = room_areas[room_id]
            
            # Calculate grid position
            col = i % grid_cols
            row = i // grid_cols
            
            # Calculate room dimensions based on area and aspect ratio
            aspect_ratio_range = self.room_types[room["type"]]["aspect_ratio"]
            aspect_ratio = random.uniform(aspect_ratio_range[0], aspect_ratio_range[1])
            
            # Calculate width and height from area and aspect ratio
            room_height = math.sqrt(area / aspect_ratio)
            room_width = area / room_height
            
            # Ensure room fits in grid cell (with some margin)
            max_width = cell_width * 0.9
            max_height = cell_height * 0.9
            
            if room_width > max_width:
                room_width = max_width
                room_height = area / room_width
            
            if room_height > max_height:
                room_height = max_height
                room_width = area / room_height
            
            # Position in grid cell (centered)
            x = col * cell_width + (cell_width - room_width) / 2
            y = row * cell_height + (cell_height - room_height) / 2
            
            positioned_rooms.append({
                "name": room["name"],
                "type": room["type"],
                "x": x,
                "y": y,
                "width": room_width,
                "height": room_height,
                "area": area
            })
        
        return positioned_rooms

    def _generate_svg(self, rooms: List[Dict], total_width: float, total_length: float) -> str:
        """Generate SVG representation of the floor plan"""
        
        # Scale factor for display (pixels per meter)
        scale = 20
        svg_width = int(total_width * scale)
        svg_height = int(total_length * scale)
        
        dwg = svgwrite.Drawing(size=(svg_width, svg_height))
        
        # Draw building outline
        dwg.add(dwg.rect(
            insert=(0, 0),
            size=(svg_width, svg_height),
            stroke='black',
            stroke_width=3,
            fill='white'
        ))
        
        # Draw rooms
        for room in rooms:
            x = room["x"] * scale
            y = room["y"] * scale
            width = room["width"] * scale
            height = room["height"] * scale
            
            # Room rectangle
            color = self.room_colors.get(room["type"], "#F0F0F0")
            dwg.add(dwg.rect(
                insert=(x, y),
                size=(width, height),
                stroke='black',
                stroke_width=1,
                fill=color
            ))
            
            # Room label
            text_x = x + width / 2
            text_y = y + height / 2
            dwg.add(dwg.text(
                room["name"],
                insert=(text_x, text_y),
                text_anchor='middle',
                dominant_baseline='middle',
                font_size='12px',
                font_family='Arial'
            ))
            
            # Area label
            area_text = f"{room['area']:.1f}m²"
            dwg.add(dwg.text(
                area_text,
                insert=(text_x, text_y + 15),
                text_anchor='middle',
                dominant_baseline='middle',
                font_size='10px',
                font_family='Arial',
                fill='gray'
            ))
        
        return dwg.tostring()

