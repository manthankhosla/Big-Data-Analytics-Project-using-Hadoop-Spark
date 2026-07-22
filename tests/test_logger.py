import unittest
from src.logger import setup_logger


class TestLoggerModule(unittest.TestCase):
    def test_logger_initialization(self):
        logger = setup_logger("TestLogger")
        self.assertEqual(logger.name, "TestLogger")
        self.assertTrue(len(logger.handlers) > 0)


if __name__ == "__main__":
    unittest.main()
