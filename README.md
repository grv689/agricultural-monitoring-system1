# Agricultural Monitoring Data Pipeline

A comprehensive data processing pipeline for agricultural monitoring systems that collect sensor data from farmlands. The pipeline processes, validates, and enriches sensor data including soil moisture, temperature, humidity, light intensity, and battery levels.

## 🚀 Features

- **Modular Architecture**: Clean separation of concerns with dedicated modules for ingestion, transformation, validation, and storage
- **DuckDB Integration**: Fast analytical queries and schema validation using DuckDB
- **Data Quality Validation**: Comprehensive data quality checks with automated reporting
- **Optimized Storage**: Columnar Parquet format with partitioning and compression
- **Anomaly Detection**: Z-score based outlier detection and correction
- **Time Series Processing**: Rolling averages and temporal analysis
- **Docker Support**: Containerized deployment with Docker and Docker Compose
- **Comprehensive Testing**: Unit tests and integration tests for all components

## 📁 Project Structure

```
agricultural-monitoring-pipeline/
├── src/                          # Source code
│   ├── __init__.py
│   ├── config.py                 # Configuration settings
│   ├── ingestion.py              # Data ingestion module
│   ├── transformation.py         # Data transformation module
│   ├── validation.py             # Data quality validation
│   ├── storage.py                # Data storage and partitioning
│   ├── pipeline.py               # Main pipeline orchestrator
│   └── data_generator.py         # Sample data generator
├── tests/                        # Unit and integration tests
│   ├── __init__.py
│   ├── test_transformation.py
│   ├── test_validation.py
│   ├── test_data_generator.py
│   └── test_pipeline_integration.py
├── data/                         # Data directories
│   ├── raw/                      # Raw Parquet files
│   ├── processed/                # Processed data
│   └── reports/                  # Quality reports
├── main.py                       # Main entry point
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker configuration
├── docker-compose.yml            # Docker Compose setup
└── README.md                     # This file
```

## 🛠️ Setup & Installation

### Prerequisites

- Python 3.11+
- Docker (optional)
- Git

### Local Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agricultural-monitoring-pipeline
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create data directories**
   ```bash
   mkdir -p data/raw data/processed data/reports
   ```

### Docker Installation

1. **Build the Docker image**
   ```bash
   docker build -t agricultural-pipeline .
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up
   ```

## 🚀 Usage

### Command Line Interface

The pipeline provides a comprehensive CLI with multiple commands:

#### Generate Sample Data
```bash
# Generate 3 days of sample data (default)
python main.py generate

# Generate 7 days of sample data
python main.py generate --days 7
```

#### Run Pipeline
```bash
# Run pipeline on all available data
python main.py run

# Run pipeline for specific date range
python main.py run --start-date 2023-06-01 --end-date 2023-06-03

# Run with different partitioning strategy
python main.py run --partition-strategy date_sensor --compression gzip
```

#### Full Pipeline (Generate + Process)
```bash
# Generate sample data and run complete pipeline
python main.py full --days 5 --partition-strategy date_sensor
```

### Programmatic Usage

```python
from src.pipeline import AgriculturalMonitoringPipeline
from datetime import date

# Initialize pipeline
pipeline = AgriculturalMonitoringPipeline()

# Run complete pipeline
results = pipeline.run_pipeline(
    start_date=date(2023, 6, 1),
    end_date=date(2023, 6, 3),
    partition_strategy='date_sensor',
    compression='snappy',
    generate_report=True
)

# Check results
if results['success']:
    print(f"Processed {results['pipeline_stats']['total_records_processed']} records")
    print(f"Quality score: {results['validation']['quality_score']:.2f}")
```

## 📊 Data Schema

### Input Schema (Raw Data)
```python
{
    "sensor_id": "string",        # Unique sensor identifier
    "timestamp": "datetime",      # ISO datetime format
    "reading_type": "string",     # temperature, humidity, soil_moisture, light_intensity, battery_level
    "value": "float",            # Sensor reading value
    "battery_level": "float"     # Battery level (0-100)
}
```

### Output Schema (Processed Data)
```python
{
    # Original fields
    "sensor_id": "string",
    "timestamp": "datetime",
    "reading_type": "string", 
    "value": "float",
    "battery_level": "float",
    
    # Enriched fields
    "timestamp_iso": "string",           # ISO 8601 format in UTC+5:30
    "calibrated_value": "float",         # Calibrated sensor value
    "is_outlier": "boolean",             # Z-score outlier flag
    "z_score": "float",                  # Z-score value
    "anomalous_reading": "boolean",      # Range-based anomaly flag
    "7_day_rolling_avg": "float",        # 7-day rolling average
    "date": "date"                       # Date for partitioning
}
```

## 🔧 Configuration

### Expected Value Ranges
```python
EXPECTED_RANGES = {
    "temperature": {"min": -10.0, "max": 50.0},
    "humidity": {"min": 0.0, "max": 100.0},
    "soil_moisture": {"min": 0.0, "max": 100.0},
    "light_intensity": {"min": 0.0, "max": 100000.0},
    "battery_level": {"min": 0.0, "max": 100.0}
}
```

### Calibration Parameters
```python
CALIBRATION_PARAMS = {
    "temperature": {"multiplier": 1.0, "offset": 0.0},
    "humidity": {"multiplier": 1.0, "offset": 0.0},
    "soil_moisture": {"multiplier": 1.0, "offset": 0.0},
    "light_intensity": {"multiplier": 1.0, "offset": 0.0},
    "battery_level": {"multiplier": 1.0, "offset": 0.0}
}
```

### Data Quality Thresholds
- **Z-Score Threshold**: 3.0 (for outlier detection)
- **Missing Value Threshold**: 10% (acceptable missing data percentage)
- **Quality Score Threshold**: 80% (minimum acceptable quality score)

## 🧪 Testing

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test Categories
```bash
# Unit tests only
pytest tests/test_transformation.py tests/test_validation.py tests/test_data_generator.py -v

# Integration tests only
pytest tests/test_pipeline_integration.py -v

# With coverage
pytest tests/ --cov=src --cov-report=html
```

### Test Coverage
The project includes comprehensive test coverage for:
- Data transformation logic
- Data quality validation
- Sample data generation
- End-to-end pipeline integration
- Error handling and edge cases

## 📈 Data Quality Reports

The pipeline generates comprehensive data quality reports in CSV format:

### Report Structure
```csv
metric_type,metric_name,metric_value,status
OVERALL_SUMMARY,Total Records,2400,INFO
OVERALL_SUMMARY,Data Quality Score,95.2,PASS
TYPE_VALIDATION,Column: sensor_id,VARCHAR,PASS
RANGE_VALIDATION,temperature - Out of Range %,2.1,PASS
QUALITY_PROFILE,temperature - Missing Values %,1.5,PASS
QUALITY_PROFILE,temperature - Anomalous Readings %,0.8,PASS
```

### Quality Metrics
- **Type Validation**: Ensures correct data types for all columns
- **Range Validation**: Checks values against expected ranges
- **Gap Analysis**: Detects missing data in time series
- **Quality Profile**: Comprehensive quality metrics per reading type
- **Overall Score**: Weighted quality score (0-100)

## 🏗️ Architecture Overview

### Pipeline Components

1. **Data Ingestion** (`src/ingestion.py`)
   - Reads Parquet files from `data/raw/`
   - Schema validation using DuckDB
   - Incremental loading support
   - Error handling and logging

2. **Data Transformation** (`src/transformation.py`)
   - Data cleaning (duplicates, missing values)
   - Outlier detection and correction
   - Timestamp processing (UTC+5:30)
   - Calibration and normalization
   - Derived field calculation

3. **Data Quality Validation** (`src/validation.py`)
   - Type validation
   - Range validation
   - Gap detection
   - Quality profiling
   - Report generation

4. **Data Storage** (`src/storage.py`)
   - Optimized Parquet storage
   - Partitioning strategies (date, sensor, date_sensor)
   - Compression (snappy, gzip, brotli)
   - Data type optimization

5. **Pipeline Orchestrator** (`src/pipeline.py`)
   - Coordinates all components
   - Error handling and recovery
   - Progress tracking and logging
   - Result aggregation

### Data Flow

```
Raw Parquet Files → Ingestion → Transformation → Validation → Storage
                                        ↓
                                   Quality Reports
```

## 🔍 Anomaly Detection Logic

### Outlier Detection
- **Method**: Z-score based detection
- **Threshold**: Z-score > 3.0
- **Correction**: Replace with median value for the reading type

### Anomalous Reading Detection
- **Method**: Range-based validation
- **Logic**: Values outside expected ranges per reading type
- **Flagging**: Boolean flag without correction

### Missing Data Handling
- **Strategy**: Fill with median (numeric) or mode (categorical)
- **Fallback**: Drop records with missing critical fields
- **Threshold**: 10% maximum missing values acceptable

## 📦 Docker Deployment

### Build and Run
```bash
# Build image
docker build -t agricultural-pipeline .

# Run container
docker run -v $(pwd)/data:/app/data agricultural-pipeline python main.py full

# Use Docker Compose
docker-compose up
```

### Docker Services
- **agricultural-pipeline**: Main processing service
- **jupyter**: Optional Jupyter notebook for data exploration
- **web-monitor**: Simple web interface for monitoring

## 🚨 Error Handling

The pipeline includes comprehensive error handling:

- **File-level errors**: Corrupt or unreadable files
- **Schema mismatches**: Invalid column types or missing columns
- **Data quality issues**: Outliers, missing values, range violations
- **Storage errors**: Disk space, permission issues
- **Resource management**: Memory limits, connection cleanup

## 📝 Logging

The pipeline provides detailed logging:

- **File logging**: `pipeline.log` with rotation
- **Console output**: Real-time progress updates
- **Structured logs**: JSON format for analysis
- **Error tracking**: Detailed error messages and stack traces

## 🔧 Customization

### Adding New Reading Types
1. Update `EXPECTED_RANGES` in `src/config.py`
2. Add calibration parameters in `CALIBRATION_PARAMS`
3. Update data generator in `src/data_generator.py`

### Custom Partitioning Strategies
1. Extend `save_optimized_storage()` in `src/storage.py`
2. Add new strategy to CLI options in `main.py`

### Custom Validation Rules
1. Add new validation methods in `src/validation.py`
2. Integrate into `validate_data()` method

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For issues and questions:
1. Check the documentation
2. Review test cases for usage examples
3. Open an issue on GitHub
4. Contact the development team

## 🔮 Future Enhancements

- Real-time streaming data processing
- Machine learning-based anomaly detection
- Web dashboard for monitoring
- Cloud storage integration (S3, GCS)
- Advanced time series forecasting
- Multi-tenant support
- API endpoints for data access
