# IceNet Fleet Management System

A comprehensive, modern web-based fleet management system for tracking vehicles, tractors, and equipment. Manage maintenance, parts inventory, expenses, and get insights into your fleet operations.

## Features

### Vehicle Management
- Add and manage multiple vehicles (cars, trucks, tractors, equipment)
- Track detailed specifications (make, model, year, VIN, license plate)
- Monitor odometer readings and engine hours
- Upload and store vehicle photos
- Track vehicle status (Active, In Maintenance, Retired)

### Maintenance Tracking
- Schedule preventive maintenance based on time, mileage, or engine hours
- Maintain complete service history for each vehicle
- Track labor hours and service providers
- Set up automated maintenance reminders
- Create custom maintenance checklists
- Record warranty information

### Parts Inventory Management
- Maintain parts catalog with categories
- Track stock levels and locations
- Set reorder points with automatic alerts
- Link parts to specific vehicles
- Track parts usage history
- Manage supplier information
- Monitor parts costs and trends

### Expense Tracking
- Record fuel purchases and track fuel efficiency
- Log maintenance and repair costs
- Track insurance, registration, and taxes
- Monitor upgrade and modification expenses
- Calculate total cost of ownership
- Analyze cost per mile/hour trends

### Analytics & Reporting
- Real-time dashboard with key metrics
- Fleet utilization statistics
- Cost trend analysis and forecasting
- Upcoming maintenance calendar
- Parts inventory status
- Vehicle comparison reports
- Export data to CSV/PDF

### Document Management
- Store vehicle documents (registration, insurance)
- Upload and organize receipts
- Keep service manuals and warranties
- Photo gallery for each vehicle

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL/SQLite** - Relational database
- **Pydantic** - Data validation
- **Alembic** - Database migrations

### Frontend
- **React 18** with TypeScript
- **Vite** - Fast build tool
- **TailwindCSS** - Utility-first CSS
- **shadcn/ui** - Beautiful UI components
- **React Query** - Server state management
- **React Router** - Client-side routing
- **Recharts** - Data visualization
- **React Hook Form + Zod** - Form handling

## Installation

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Initialize the database:
```bash
alembic upgrade head
```

Run the development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Usage

### Quick Start

1. **Add Your First Vehicle**
   - Click "Add Vehicle" on the dashboard
   - Enter vehicle details (make, model, year, etc.)
   - Set current odometer/hours reading
   - Upload a photo (optional)

2. **Schedule Maintenance**
   - Go to the vehicle details page
   - Click "Schedule Maintenance"
   - Set interval (miles, hours, or days)
   - Choose maintenance type

3. **Track Expenses**
   - Click "Add Expense" from any vehicle page
   - Select expense type (fuel, maintenance, etc.)
   - Enter cost and details

4. **Manage Parts Inventory**
   - Navigate to "Parts" section
   - Add parts to your inventory
   - Set reorder points for critical parts
   - Link parts to vehicles when used

5. **View Analytics**
   - Dashboard shows key metrics
   - View cost trends over time
   - Monitor upcoming maintenance
   - Check parts inventory status

## Database Schema

The system uses a normalized relational database with the following main tables:
- `vehicles` - Vehicle/equipment information
- `maintenance_records` - Service history
- `maintenance_schedules` - Recurring maintenance tasks
- `parts` - Parts inventory
- `parts_usage` - Parts usage tracking
- `expenses` - All financial transactions
- `documents` - File storage metadata
- `reminders` - Automated alerts

## API Documentation

Once the backend is running, visit http://localhost:8000/docs for interactive API documentation powered by Swagger UI.

## Configuration

Configuration is managed through environment variables. Copy `.env.example` to `.env` and adjust:

```env
DATABASE_URL=sqlite:///./fleet.db
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=http://localhost:5173
```

## Development

### Project Structure

```
IceNet-Fleet/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── core/         # Core configuration
│   │   └── main.py       # Application entry
│   ├── alembic/          # Database migrations
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── hooks/        # Custom hooks
│   │   ├── lib/          # Utilities
│   │   └── App.tsx       # Main app component
│   ├── public/           # Static assets
│   └── package.json
└── README.md
```

### Running Tests

Backend tests:
```bash
cd backend
pytest
```

Frontend tests:
```bash
cd frontend
npm test
```

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

MIT License - see LICENSE file for details

## Support

For questions or issues, please open an issue on GitHub.

---

Built with ❤️ for fleet managers, farmers, and equipment enthusiasts
