import unittest
from chemistry_anomaly import outlier_detection

class TestOutlierDetector(unittest.TestCase):
    def test_outlier_detector_init(self):
        detector = outlier_detection.OutlierDetector()
        self.assertEqual(detector.mean, 0.0)
        self.assertEqual(detector.std_dev, 1.0)
        self.assertEqual(detector.count, 0)

    def test_outlier_detector_update(self):
        detector = outlier_detection.OutlierDetector()
        detector.update(5.0)
        self.assertEqual(detector.mean, 5.0)
        self.assertAlmostEqual(detector.std_dev, math.sqrt(15), places=3)
        self.assertEqual(detector.count, 1)

    def test_outlier_detector_detect_outlier(self):
        detector = outlier_detection.OutlierDetector()
        detector.update(10.0)
        self.assertTrue(detector.detect_outlier(11.0))
        self.assertFalse(detector.detect_outlier(9.0))

if __name__ == "__main__":
    unittest.main()
