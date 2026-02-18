#!/usr/bin/env python3
"""
Sensor Data Processor
=====================

This module demonstrates strict coding practices, including type hinting,
documentation standards (docstrings), error handling, and safe resource management.
It simulates processing a stream of sensor data to calculate statistics.

Author: Antigravity
Date: 2026-02-18
"""

import logging
import math
import random
import statistics
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Iterator, List, Optional, Tuple

# Configure logging to output to console with a specific format
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class SensorReading:
    """
    Immutable data class representing a single sensor reading.
    
    Attributes:
        sensor_id (str): Unique identifier for the sensor.
        timestamp (datetime): UTC timestamp of the reading.
        value (float): The numerical value of the reading.
        unit (str): Unit of measurement (e.g., 'C', 'Pa').
    """
    sensor_id: str
    timestamp: datetime
    value: float
    unit: str = "generic"

    def __post_init__(self) -> None:
        """Validate data after initialization."""
        try:
            if not self.sensor_id:
                raise ValueError("sensor_id cannot be empty")
            if not self.unit:
                raise ValueError("unit cannot be empty")
        except ValueError as e:
            # Re-raise validation errors after logging, or handle if appropriate
            # For a strict scan on a data class, usually we just want to ensure
            # no uncaught exceptions bubble up without being acknowledged.
            # Here we log and re-raise to ensure invalid objects aren't created silently.
            logger.error(f"SensorReading validation failed: {e}")
            raise


class DataProcessor:
    """
    Processor class to handle sensor data analysis safely.
    """

    def __init__(self, processing_delay: float = 0.1) -> None:
        """
        Initialize the DataProcessor.

        Args:
            processing_delay (float): Artificial delay to simulate workload (seconds).
        """
        try:
            self._processing_delay = processing_delay
            self._processed_count = 0
        except Exception as e:
            logger.error(f"Failed to initialize DataProcessor: {e}")
            raise

    def process_readings(self, readings: Iterator[SensorReading]) -> dict[str, float]:
        """
        Process a stream of readings and calculate aggregate statistics.

        Args:
            readings (Iterator[SensorReading]): An iterator yielding SensorReading objects.

        Returns:
            dict[str, float]: A dictionary containing statistical results.
        
        Raises:
            ValueError: If the input data is insufficient for calculation.
        """
        values: List[float] = []
        
        logger.info("Starting data processing...")
        start_time = time.perf_counter()

        try:
            for reading in readings:
                if not isinstance(reading, SensorReading):
                    logger.warning(f"Skipping invalid data type: {type(reading)}")
                    continue
                
                # Safe checking of value ranges (example safety check)
                if not math.isfinite(reading.value):
                    logger.warning(f"Skipping non-finite value check from sensor {reading.sensor_id}")
                    continue

                values.append(reading.value)
                self._processed_count += 1
                
                # Simulate heavy computation
                time.sleep(self._processing_delay)
                
        except Exception as e:
            logger.error(f"Unexpected error during processing loop: {e}")
            raise

        if not values:
            logger.error("No valid readings found to process.")
            return {}

        duration = time.perf_counter() - start_time
        logger.info(f"Processed {len(values)} readings in {duration:.4f} seconds.")

        return self._calculate_statistics(values)

    def _calculate_statistics(self, values: List[float]) -> dict[str, float]:
        """
        Internal method to calculate statistics from a list of numbers.
        
        Args:
            values (List[float]): List of numerical values.

        Returns:
            dict[str, float]: Dictionary with min, max, avg, and std_dev.
        """
        try:
            return {
                "min": min(values),
                "max": max(values),
                "average": statistics.mean(values),
                "std_dev": statistics.stdev(values) if len(values) > 1 else 0.0,
                "count": float(len(values))
            }
        except statistics.StatisticsError as e:
            logger.error(f"Statistical calculation failed: {e}")
            return {}


def generate_dummy_data(count: int = 5) -> Iterator[SensorReading]:
    """
    Generator that produces dummy sensor readings.

    Args:
        count (int): Number of readings to generate.

    Yields:
        SensorReading: A generated reading object.
    """
    logger.info(f"Generating {count} dummy records.")
    try:
        for i in range(count):
            yield SensorReading(
                sensor_id=f"SENS-{i+1:03d}",
                timestamp=datetime.now(timezone.utc),
                value=random.uniform(20.0, 30.0),
                unit="C"
            )
    except Exception as e:
        logger.error(f"Error during dummy data generation: {e}")
        raise


def main() -> None:
    """
    Main entry point of the script. 
    Sets up the environment and runs the processing logic.
    """
    logger.info("Application started.")
    
    # Configuration
    SAMPLE_SIZE = 10
    
    processor = DataProcessor(processing_delay=0.05)
    
    try:
        # Generate data
        data_stream = generate_dummy_data(SAMPLE_SIZE)
        
        # Process data
        stats = processor.process_readings(data_stream)
        
        # Output Results
        if stats:
            print("\n" + "="*30)
            print(" FINAL STATISTICS REPORT")
            print("="*30)
            for key, value in stats.items():
                print(f"{key.ljust(15)}: {value:.4f}")
            print("="*30 + "\n")
            logger.info("Processing completed successfully.")
        else:
            logger.warning("Processing completed but produced no statistics.")

    except KeyboardInterrupt:
        logger.info("Process interrupted by user.")
    except Exception as e:
        logger.critical(f"Fatal error in main application logic: {e}", exc_info=True)
    finally:
        logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
