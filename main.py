#!/usr/bin/env python3
"""
Main entry point for the agricultural monitoring data pipeline.
"""

import logging
import argparse
from datetime import date, datetime
from pathlib import Path
import sys

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.pipeline import AgriculturalMonitoringPipeline
from src.data_generator import AgriculturalDataGenerator
from src.config import RAW_DATA_DIR, PROCESSED_DATA_DIR, REPORTS_DIR

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('pipeline.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def generate_sample_data(num_days: int = 3):
    """Generate sample data files for testing."""
    logger.info(f"Generating {num_days} days of sample data")
    
    generator = AgriculturalDataGenerator()
    files = generator.generate_test_dataset(num_days=num_days)
    
    logger.info(f"Generated {len(files)} sample files:")
    for file_path in files:
        logger.info(f"  - {file_path}")
    
    return files


def run_pipeline(start_date: str = None, end_date: str = None, 
                partition_strategy: str = 'date_sensor',
                compression: str = 'snappy'):
    """Run the agricultural monitoring pipeline."""
    logger.info("Starting agricultural monitoring pipeline")
    
    # Parse dates if provided
    start_dt = None
    end_dt = None
    
    if start_date:
        start_dt = datetime.strptime(start_date, '%Y-%m-%d').date()
    if end_date:
        end_dt = datetime.strptime(end_date, '%Y-%m-%d').date()
    
    # Initialize and run pipeline
    pipeline = AgriculturalMonitoringPipeline()
    
    try:
        results = pipeline.run_pipeline(
            start_date=start_dt,
            end_date=end_dt,
            partition_strategy=partition_strategy,
            compression=compression,
            generate_report=True
        )
        
        if results["success"]:
            logger.info("Pipeline completed successfully!")
            
            # Print summary
            stats = results["pipeline_stats"]
            logger.info(f"Files processed: {stats['total_files_processed']}")
            logger.info(f"Records processed: {stats['total_records_processed']}")
            
            if "storage" in results:
                storage_info = results["storage"]["storage_info"]
                logger.info(f"Data stored at: {storage_info['storage_path']}")
                logger.info(f"Files created: {storage_info['files_count']}")
            
            if "validation" in results:
                quality_score = results["validation"]["quality_score"]
                logger.info(f"Data quality score: {quality_score:.2f}")
            
            if "reports" in results and results["reports"]["success"]:
                logger.info("Reports generated:")
                for report in results["reports"]["reports"]:
                    logger.info(f"  - {report['type']}: {report['path']}")
            
        else:
            logger.error(f"Pipeline failed: {results.get('error', 'Unknown error')}")
            return False
            
    except Exception as e:
        logger.error(f"Pipeline execution failed: {str(e)}")
        return False
    
    return True


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Agricultural Monitoring Data Pipeline')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate data command
    generate_parser = subparsers.add_parser('generate', help='Generate sample data')
    generate_parser.add_argument('--days', type=int, default=3, 
                               help='Number of days to generate (default: 3)')
    
    # Run pipeline command
    run_parser = subparsers.add_parser('run', help='Run the data pipeline')
    run_parser.add_argument('--start-date', type=str, 
                          help='Start date (YYYY-MM-DD)')
    run_parser.add_argument('--end-date', type=str, 
                          help='End date (YYYY-MM-DD)')
    run_parser.add_argument('--partition-strategy', type=str, 
                          choices=['date', 'sensor', 'date_sensor', 'none'],
                          default='date_sensor',
                          help='Storage partitioning strategy (default: date_sensor)')
    run_parser.add_argument('--compression', type=str,
                          choices=['snappy', 'gzip', 'brotli'],
                          default='snappy',
                          help='Compression algorithm (default: snappy)')
    
    # Full pipeline command (generate + run)
    full_parser = subparsers.add_parser('full', help='Generate sample data and run pipeline')
    full_parser.add_argument('--days', type=int, default=3,
                           help='Number of days to generate (default: 3)')
    full_parser.add_argument('--partition-strategy', type=str,
                           choices=['date', 'sensor', 'date_sensor', 'none'],
                           default='date_sensor',
                           help='Storage partitioning strategy (default: date_sensor)')
    full_parser.add_argument('--compression', type=str,
                           choices=['snappy', 'gzip', 'brotli'],
                           default='snappy',
                           help='Compression algorithm (default: snappy)')
    
    args = parser.parse_args()
    
    if args.command == 'generate':
        generate_sample_data(args.days)
        
    elif args.command == 'run':
        success = run_pipeline(
            start_date=args.start_date,
            end_date=args.end_date,
            partition_strategy=args.partition_strategy,
            compression=args.compression
        )
        sys.exit(0 if success else 1)
        
    elif args.command == 'full':
        # Generate sample data first
        generate_sample_data(args.days)
        
        # Then run pipeline
        success = run_pipeline(
            partition_strategy=args.partition_strategy,
            compression=args.compression
        )
        sys.exit(0 if success else 1)
        
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
