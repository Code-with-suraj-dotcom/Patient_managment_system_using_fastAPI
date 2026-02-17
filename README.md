# FastAPI Patient Management System

A RESTful API built with FastAPI for managing patient records with BMI calculation and health verdict classification.

## Features

- **Web-based Frontend** for managing patients directly from your browser
- Create, read, update, and delete patient records
- Search patients by ID and sort by height, weight, or BMI
- Automatic BMI calculation based on height and weight
- Health verdict classification (Underweight, Normal weight, Overweight, Obese)
- Data persistence using JSON file storage
- Input validation with Pydantic

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd FastAPI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv myenv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     myenv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source myenv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Start the development server**
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the application**
   - Frontend UI: http://127.0.0.1:8000
   - Interactive API documentation (Swagger UI): http://127.0.0.1:8000/docs
   - Alternative API documentation (ReDoc): http://127.0.0.1:8000/redoc

## Frontend

The app includes a built-in web UI served at the root URL (`/`). It provides five tabs:

| Tab | Description |
|-----|-------------|
| **All Patients** | View all patients in a table with delete buttons |
| **Add Patient** | Form to create a new patient record |
| **Update Patient** | Load a patient by ID, edit fields, and save |
| **Search** | Look up a single patient by ID |
| **Sort** | Sort patients by height, weight, or BMI |

Built with plain HTML + JavaScript — no build tools or frameworks required.

## API Endpoints

### Get All Patients
- **GET** `/view`
- Returns all patient records

### Get Patient by ID
- **GET** `/patient/{patient_id}`
- Returns details of a specific patient

### Sort Patients
- **GET** `/sort?sort_by=height&order=asc`
- Sort patients by `height`, `weight`, or `bmi` in `asc` or `desc` order

### Create Patient
- **POST** `/create`
- Create a new patient record
- Request body requires: id, name, city, age, gender, height, weight

### Update Patient
- **PUT** `/update/{patient_id}`
- Update an existing patient's information
- Request body accepts partial updates

### Delete Patient
- **DELETE** `/delete/{patient_id}`
- Remove a patient record from the system

## Data Structure

The application stores patient data in `patients.json`. Each patient record includes:
- **id**: Unique identifier (e.g., "P001")
- **name**: Patient's full name
- **city**: City of residence
- **age**: Age in years (1-119)
- **gender**: "male", "female", or "other"
- **height**: Height in meters
- **weight**: Weight in kilograms
- **bmi**: Body Mass Index (automatically calculated)
- **verdict**: Health classification (automatically determined)

## Project Structure

```
FastAPI/
├── main.py              # Main application file with API endpoints
├── patients.json        # Patient data storage
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── static/
│   └── index.html       # Frontend UI (HTML + JS)
└── myenv/               # Virtual environment (not tracked in git)
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Notes

- The `patients.json` file contains sample data for testing
- Each user should maintain their own patient database
- BMI and health verdicts are calculated automatically based on WHO standards

## License

This project is open source and available under the MIT License.
