import unittest
from chemistry_anomaly import anomaly_detector

class TestAnomalyDetector(unittest.TestCase):
    def test_init(self):
        detector = anomaly_detector.AnomalyDetector()
        self.assertEqual(detector.window_size, 100)
        self.assertEqual(detector.data_points, [])
        self.assertIsNone(detector.threshold)

    def test_update(self):
        detector = anomaly_detector.AnomalyDetector()
        detector.update(1.0)
        self.assertEqual(len(detector.data_points), 1)
        self.assertIsNotNone(detector.threshold)

    def test_is_anomaly(self):
        detector = anomaly_detector.AnomalyDetector()
        detector.data_points.append(1.0)
        detector._update_threshold()
        self.assertTrue(anomaly_detector.is_anomaly(2.0, detector))

    def test_main(self):
        # Test the main function is not part of the public API
        pass

if __name__ == "__main__":
    unittest.main()
