# SAP Sales Order Analyzer

## Overview

The SAP Sales Order Analyzer is a Flask-based web application designed to help users upload, analyze, and visualize SAP sales order data from CSV files. The application provides automated data processing, interactive filtering, KPI calculations, and dynamic visualizations to understand sales trends and patterns. Users can upload CSV files containing sales order data, view comprehensive dashboards with key metrics, apply filters for detailed analysis, and download filtered results.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Technology Stack**: Server-side rendered HTML templates using Jinja2, Bootstrap 5 for responsive UI components, and Plotly.js for client-side chart rendering.

**Design Pattern**: Traditional multi-page application (MPA) with form-based navigation. The application uses two main views: an upload page (index.html) and a dashboard page (dashboard.html).

**Rationale**: This approach was chosen for simplicity and minimal JavaScript complexity. Server-side rendering ensures reliable data display and reduces client-side processing overhead. Bootstrap provides a professional, responsive interface without custom CSS framework development.

**State Management**: Flask sessions store user-specific data between requests, including uploaded filenames and processed data references. Session data is cleared on return to the home page to ensure clean state.

### Backend Architecture

**Framework**: Flask microframework with modular separation of concerns.

**Core Components**:
- **app.py**: Main application controller handling routing, file uploads, session management, and view rendering
- **data_processing.py**: SAPDataProcessor class encapsulating all data manipulation logic (reading, validation, cleaning, KPI calculations)
- **visualizations.py**: Chart generation functions using Plotly, returning JSON-serialized chart objects for frontend rendering

**Design Pattern**: Service-oriented architecture where data processing and visualization logic are separated from request handling. The SAPDataProcessor class follows the single responsibility principle by managing the complete data lifecycle for a single uploaded file.

**Rationale**: Modular separation allows independent testing and maintenance of business logic. Flask was selected for its lightweight nature and minimal boilerplate, suitable for a focused analytics application.

### Data Processing Pipeline

**Library**: Pandas for data manipulation and NumPy for numerical operations.

**Pipeline Stages**:
1. **File Upload & Validation**: Secure filename handling, file extension validation, and size limits (16MB maximum)
2. **CSV Reading**: Pandas read_csv with error handling
3. **Column Validation**: Verification of required columns (SalesOrderID, CustomerName, Material, Region, SalesOrganization, OrderDate, NetValue)
4. **Data Cleaning**: Date parsing, numeric conversion, null value removal, invalid data filtering, and chronological sorting
5. **KPI Calculation**: Aggregation of metrics from cleaned data
6. **Filtering**: Dynamic data subsetting based on user-selected criteria

**Rationale**: Pandas provides efficient tabular data operations and built-in data cleaning capabilities. The multi-stage pipeline ensures data quality before analysis and visualization.

### Visualization Strategy

**Library**: Plotly for interactive charts with JSON serialization for client-side rendering.

**Chart Types**:
- Line chart with area fill for sales trends over time
- Bar chart for top products by revenue
- Pie chart for regional sales distribution

**Rendering Approach**: Charts are generated server-side as Plotly figure objects, serialized to JSON using PlotlyJSONEncoder, and rendered client-side using Plotly.js.

**Rationale**: Plotly provides interactive features (zoom, pan, hover tooltips) without custom JavaScript development. Server-side generation ensures consistent styling and reduces client-side computation.

### File Storage

**Approach**: Local filesystem storage in an 'uploads' directory with secure filename sanitization using Werkzeug utilities.

**File Lifecycle**: Files are saved on upload and persist on disk. No automatic cleanup mechanism is implemented.

**Alternatives Considered**: Cloud storage (S3, Azure Blob) was not implemented to minimize external dependencies and maintain simplicity for the initial version.

**Trade-offs**: Local storage is simple but not scalable for production multi-user scenarios. Future enhancements could include temporary storage with automatic cleanup or database-backed file management.

### Session Management

**Mechanism**: Flask's built-in session system with a secret key for signing cookies.

**Session Configuration**: Secret key sourced from environment variable (SESSION_SECRET) with fallback to runtime-generated token.

**Data Stored**: Session maintains references to uploaded files and processed data to persist state across dashboard interactions.

**Security**: Secure random token generation and environment-based configuration support production security requirements.

## External Dependencies

### Python Libraries

- **Flask**: Web framework for routing, templating, and request handling
- **Pandas**: Data manipulation, CSV processing, and aggregation operations
- **NumPy**: Numerical operations and data type conversions
- **Plotly**: Interactive visualization library for chart generation
- **Werkzeug**: Utilities for secure filename handling (included with Flask)

### Frontend Libraries (CDN)

- **Bootstrap 5.3.0**: CSS framework for responsive UI components
- **Plotly.js 2.26.0**: Client-side chart rendering library

### Infrastructure

- **File System**: Local directory ('uploads/') for CSV file storage
- **Environment Variables**: SESSION_SECRET for session security configuration

### No Database

The application currently operates without a traditional database. All data is processed in-memory using Pandas DataFrames with source data persisted as CSV files in the filesystem.

**Rationale**: The application's design focuses on single-session analysis of uploaded files rather than multi-user data persistence. In-memory processing with Pandas is sufficient for the current scope and provides fast query performance for typical sales order datasets.

**Future Considerations**: A database (PostgreSQL, SQLite) could be added to support multi-user scenarios, historical data retention, user authentication, and saved filter configurations.
