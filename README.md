# AI Architect MVP

A student project demonstrating AI-powered architectural floor plan generation. This minimal viable product generates 2D floor plans based on user input parameters.

## Features

- 🏠 Generate residential floor plans
- 📐 Customizable dimensions and room counts
- 🎨 Visual SVG output with room labels
- 🔧 Rule-based room placement algorithm
- 🌐 Simple web interface

## Technology Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML/CSS/JavaScript
- **Visualization**: SVG generation
- **Architecture**: RESTful API

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   cd backend
   python main.py
   ```

3. **Open in Browser**
   Navigate to `http://localhost:8000`

## Project Structure

```
ai-architect-mvp/
├── backend/
│   ├── main.py                 # FastAPI application
│   └── floor_plan_generator.py # Core generation logic
├── frontend/
│   └── index.html              # Web interface
├── data/                       # Future: training data
├── docs/                       # Documentation
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## How It Works

1. **Input Processing**: User provides building dimensions and room requirements
2. **Room Planning**: Algorithm calculates optimal room sizes and positions
3. **Layout Generation**: Rooms are placed using a grid-based approach
4. **Visualization**: SVG floor plan is generated and displayed

## Current Limitations

- Only supports rectangular buildings
- Simple grid-based room placement
- No building code validation
- Limited to residential buildings
- 2D output only

## Future Enhancements

- [ ] AI/ML integration for smarter layouts
- [ ] 3D visualization
- [ ] Building code compliance
- [ ] Multiple building types
- [ ] CAD file export
- [ ] Real-time collaboration

## Development Roadmap

### Phase 1: Foundation ✅
- [x] Basic FastAPI backend
- [x] Simple room placement algorithm
- [x] SVG visualization
- [x] Web interface

### Phase 2: Intelligence (Next)
- [ ] Collect training data
- [ ] Implement basic neural network
- [ ] Add user feedback system
- [ ] Improve layout quality

### Phase 3: Scale
- [ ] Multiple building types
- [ ] 3D visualization
- [ ] Professional features

## Contributing

This is a student project, but contributions are welcome! Please feel free to:

- Report bugs
- Suggest features
- Submit pull requests
- Share feedback

## License

MIT License - feel free to use this for learning and experimentation.

## Contact

Created as a student MVP project for AI-powered architectural design.

