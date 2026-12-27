"""
Main entry point for the chemistry anomaly detector.

This module provides a streaming outlier detector with adaptive thresholds,
specifically designed to detect anomalies in reaction balancing and stoichiometry.
"""

import collections
from typing import Dict, List

class AnomalyDetector:
    """
    A streaming outlier detector with adaptive thresholds.

    This class uses the Z-score method to calculate anomaly scores for each data point.
    The threshold is updated adaptively based on the mean and standard deviation of the data points.

    Attributes:
        data_points (List[float]): A list of data points.
        threshold (float): The current threshold value.
        window_size (int): The size of the sliding window.
    """

    def __init__(self, window_size: int = 100):
        """
        Initializes the AnomalyDetector.

        Args:
            window_size (int): The size of the sliding window. Defaults to 100.
        """
        self.data_points = collections.deque(maxlen=window_size)
        self.threshold = None
        self.window_size = window_size

    def update(self, value: float) -> bool:
        """
        Updates the data points and calculates the anomaly score.

        Args:
            value (float): The new data point.

        Returns:
            bool: True if the data point is an anomaly, False otherwise.
        """
        self.data_points.append(value)
        self._update_threshold()
        return self.is_anomaly(value)

    def _update_threshold(self) -> None:
        """
        Updates the threshold value based on the mean and standard deviation of the data points.
        """
        if len(self.data_points) < 2:
            self.threshold = None
            return

        mean = sum(self.data_points) / len(self.data_points)
        std_dev = (sum((x - mean) ** 2 for x in self.data_points) / len(self.data_points)) ** 0.5
        self.threshold = mean + 3 * std_dev

    def is_anomaly(self, value: float) -> bool:
        """
        Checks if a data point is an anomaly based on the threshold.

        Args:
            value (float): The data point to check.

        Returns:
            bool: True if the data point is an anomaly, False otherwise.
        """
        return self.threshold is not None and abs(value - sum(self.data_points) / len(self.data_points)) > 3 * (sum((x - sum(self.data_points) / len(self.data_points)) ** 2 for x in self.data_points) / len(self.data_points)) ** 0.5

def main() -> None:
    """
    A simple example usage of the AnomalyDetector.
    """
    detector = AnomalyDetector()
    data_points = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for value in data_points:
        print(f"Data point: {value}, Anomaly: {detector.update(value)}")

if __name__ == "__main__":
    main()
