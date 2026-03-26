import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
from utils.load import save_to_csv
class TestLoad(unittest.TestCase):
    def test_save_to_csv(self):
        df = pd.DataFrame({'col1': [1, 2], 'col2': [3, 4]})
        with patch('pandas.DataFrame.to_csv') as mock_to_csv:
            save_to_csv(df, "dummy.csv")
            mock_to_csv.assert_called_once_with("dummy.csv", index=False)
if __name__ == '__main__':
    unittest.main()