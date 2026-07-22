import unittest
import pandas as pd
from src.data_generator import generate_synthetic_bank_data


class TestDataGenerator(unittest.TestCase):
    def test_data_generation_shape(self):
        output_file = generate_synthetic_bank_data(num_records=100, num_features=10, output_path="data/test_sample.csv")
        df = pd.read_csv(output_file)
        self.assertEqual(len(df), 100)
        self.assertIn("ROA", df.columns)
        self.assertIn("bank_id", df.columns)


if __name__ == "__main__":
    unittest.main()
