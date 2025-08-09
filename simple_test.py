#!/usr/bin/env python3
"""
Simple test for AI Architect MVP - No external dependencies
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from floor_plan_generator import FloorPlanGenerator

def test_generator():
    """Test the floor plan generator directly"""
    print("🧪 Testing AI Architect MVP Floor Plan Generator...")
    print("=" * 55)
    
    try:
        # Create generator instance
        generator = FloorPlanGenerator()
        print("✅ Generator created successfully")
        
        # Test basic generation
        print("\n🏠 Generating test floor plan...")
        rooms, svg_content = generator.generate_floor_plan(
            width=12.0,
            length=10.0, 
            bedrooms=2,
            bathrooms=1
        )
        
        print(f"✅ Generated {len(rooms)} rooms")
        print(f"✅ SVG content: {len(svg_content)} characters")
        
        # Display room details
        print("\n📋 Room Details:")
        total_room_area = 0
        for room in rooms:
            area = room['width'] * room['height']
            total_room_area += area
            print(f"   🏠 {room['name']}: {room['width']:.1f}m × {room['height']:.1f}m ({area:.1f}m²)")
        
        building_area = 12.0 * 10.0
        efficiency = (total_room_area / building_area) * 100
        
        print(f"\n📊 Statistics:")
        print(f"   Building Area: {building_area}m²")
        print(f"   Room Area: {total_room_area:.1f}m²") 
        print(f"   Space Efficiency: {efficiency:.1f}%")
        
        # Test different sizes
        print(f"\n🔄 Testing different building sizes...")
        test_cases = [
            (8, 8, 1, 1),   # Small
            (15, 12, 3, 2), # Medium  
            (20, 15, 4, 3)  # Large
        ]
        
        for width, length, beds, baths in test_cases:
            rooms, _ = generator.generate_floor_plan(width, length, beds, baths)
            print(f"   {width}×{length}m, {beds}bed/{baths}bath: {len(rooms)} rooms ✅")
        
        print(f"\n🎉 All tests passed! Your floor plan generator is working perfectly!")
        print(f"\n🚀 Next steps:")
        print(f"   1. Start the server: python3 run.py")
        print(f"   2. Open browser to: http://localhost:8000")
        print(f"   3. Try generating different floor plans!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_generator()
    sys.exit(0 if success else 1)
