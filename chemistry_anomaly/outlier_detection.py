"""
Chemistry Anomaly Detector - Outlier Detection Module

This module contains a streaming outlier detector with adaptive thresholds.

The algorithm works as follows:
1. Initialize the mean and standard deviation of the data.
2. For each new data point, calculate its z-score (distance from mean in terms of std dev).
3. If the z-score is greater than 3 (i.e., it's an outlier), mark it as such.

The algorithm adapts to changing data distributions by updating the mean and standard
deviation with each new data point.
"""

import math

class OutlierDetector:
    def __init__(self):
        self.mean = 0.0
        self.std_dev = 1.0
        self.count = 0

    def update(self, value):
        """
        Update the mean and standard deviation with a new data point.

        Args:
            value (float): The new data point.
        """
        self.count += 1
        delta = value - self.mean
        self.mean += delta / self.count
        self.std_dev = math.sqrt((self.count - 1) * self.std_dev**2 + delta**2 / self.count)

    def detect_outlier(self, value):
        """
        Detect if a data point is an outlier.

        Args:
            value (float): The data point to check.

        Returns:
            bool: True if the data point is an outlier, False otherwise.
        """
        z_score = abs((value - self.mean) / self.std_dev)
        return z_score > 3

def main():
    detector = OutlierDetector()
    values = [1.0, 2.0, 3.0, 4.0, 5.0]
    for value in values:
        detector.update(value)
        print(f"Value: {value}, Outlier: {detector.detect_outlier(value)}")

if __name__ == "__main__":
    main()
