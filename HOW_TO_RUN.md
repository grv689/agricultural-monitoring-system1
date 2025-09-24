# How to Run the Agricultural Monitoring Pipeline

This document provides step-by-step instructions to run the agricultural monitoring data pipeline.

## Prerequisites

- Python 3.9+ installed
- Terminal/Command line access

## Step-by-Step Instructions

### Step 1: Navigate to Project Directory
```bash
cd "/Users/tijiljha/Documents/SHARE FOLDER"
```

### Step 2: Check Project Structure
```bash
ls -la
```
You should see:
- `src/` directory (source code)
- `tests/` directory (unit tests)
- `data/` directory (data storage)
- `main.py` (main entry point)
- `requirements.txt` (dependencies)

### Step 3: Install Dependencies
```bash
python3 -m pip install -r requirements.txt
```
This installs:
- duckdb==0.9.2
- pandas==2.1.4
- pyarrow==14.0.2
- numpy==1.24.3
- pytest==7.4.3
- python-dateutil==2.8.2
- pytz==2023.3

### Step 4: Create Data Directories
```bash
mkdir -p data/raw data/processed data/reports
```

### Step 5: Run Complete Pipeline (Recommended)
```bash
python3 main.py full --days 3
```
This command:
- Generates 3 days of sample sensor data
- Runs the complete data processing pipeline
- Creates data quality reports
- Stores processed data with partitioning

**Expected Output:**
```
2025-09-23 15:08:16,163 - __main__ - INFO - Generating 3 days of sample data
2025-09-23 15:08:16,237 - __main__ - INFO - Generated 3 sample files:
2025-09-23 15:08:16,237 - __main__ - INFO -   - /Users/tijiljha/Documents/SHARE FOLDER/data/raw/2023-06-01.parquet
2025-09-23 15:08:16,237 - __main__ - INFO -   - /Users/tijiljha/Documents/SHARE FOLDER/data/raw/2023-06-02.parquet
2025-09-23 15:08:16,237 - __main__ - INFO -   - /Users/tijiljha/Documents/SHARE FOLDER/data/raw/2023-06-03.parquet
2025-09-23 15:08:16,237 - __main__ - INFO - Starting agricultural monitoring pipeline
...
2025-09-23 15:08:16,587 - __main__ - INFO - Pipeline completed successfully!
2025-09-23 15:08:16,587 - __main__ - INFO - Files processed: 3
2025-09-23 15:08:16,587 - __main__ - INFO - Records processed: 3600
2025-09-23 15:08:16,587 - __main__ - INFO - Data quality score: 97.94
```

## Alternative Commands

### Generate Sample Data Only
```bash
python3 main.py generate --days 3
```

### Run Pipeline on Existing Data
```bash
python3 main.py run
```

### Run Pipeline with Different Partitioning
```bash
python3 main.py run --partition-strategy date_sensor --compression snappy
```

### Run Pipeline with No Partitioning
```bash
python3 main.py run --partition-strategy none --compression gzip
```

### Run Pipeline for Specific Date Range
```bash
python3 main.py run --start-date 2023-06-01 --end-date 2023-06-03
```

## Check Results

### View Generated Files
```bash
ls -la data/raw/
```
Should show 3 Parquet files:
- `2023-06-01.parquet`
- `2023-06-02.parquet`
- `2023-06-03.parquet`

### View Processed Data
```bash
ls -la data/processed/
```

### View Data Quality Reports
```bash
ls -la data/reports/
```

### View Data Quality Report Content
```bash
cat data/reports/data_quality_report_*.csv
```

## Run Tests

### Run All Tests
```bash
python3 -m pytest tests/ -v
```

### Run Specific Test Categories
```bash
# Data generator tests
python3 -m pytest tests/test_data_generator.py -v

# Transformation tests
python3 -m pytest tests/test_transformation.py -v

# Validation tests
python3 -m pytest tests/test_validation.py -v

# Integration tests
python3 -m pytest tests/test_pipeline_integration.py -v
```

## View Help

### Main Help
```bash
python3 main.py --help
```

### Command-Specific Help
```bash
python3 main.py generate --help
python3 main.py run --help
python3 main.py full --help
```

## Expected Results

After running the pipeline, you should have:

### Input Data (data/raw/)
- 3 Parquet files with sensor data
- Each file contains ~1,210 records
- Data includes: sensor_id, timestamp, reading_type, value, battery_level

### Processed Data (data/processed/)
- Partitioned Parquet files organized by date and sensor
- Optimized storage with compression
- Enriched data with derived fields

### Reports (data/reports/)
- `data_quality_report_*.csv` - Detailed quality metrics
- `pipeline_summary_*.json` - Complete execution summary

### Sample Data Quality Report
```csv
metric_type,metric_name,metric_value,status
OVERALL_SUMMARY,Total Records,3600,INFO
OVERALL_SUMMARY,Data Quality Score,97.94444444444444,PASS
RANGE_VALIDATION,temperature - Out of Range %,0.00%,PASS
RANGE_VALIDATION,humidity - Out of Range %,0.83%,PASS
...
```

## Troubleshooting

### If Dependencies Fail to Install
```bash
pip3 install --user -r requirements.txt
```

### If Permission Errors
```bash
chmod +x main.py
```

### If No Data Files Found
```bash
# Make sure to generate data first
python3 main.py generate --days 1
```

### If Memory Issues
```bash
# Reduce data size
python3 main.py full --days 1
```

## Quick Test Command
```bash
# Generate 1 day of data and process it (fastest test)
python3 main.py full --days 1 --partition-strategy none
```

## Summary

The pipeline successfully:
1. ✅ Generates realistic sensor data
2. ✅ Processes data through ingestion, transformation, validation, and storage
3. ✅ Creates comprehensive data quality reports
4. ✅ Supports multiple partitioning and compression strategies
5. ✅ Provides detailed logging and error handling
6. ✅ Achieves high data quality scores (97%+)

**Total Processing Time:** ~1-2 seconds for 3 days of data
**Data Quality Score:** 97.94% - 98.31%
**Files Generated:** 3 input files + 40+ processed files + quality reports
