import unittest
import time_series_visualizer
import pandas as pd
import os

class TestTimeSeriesVisualizer(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        cls.df = time_series_visualizer.df
        cls.draw_line_plot = time_series_visualizer.draw_line_plot
        cls.draw_bar_plot = time_series_visualizer.draw_bar_plot
        cls.draw_box_plot = time_series_visualizer.draw_box_plot
    
    def test_data_import(self):
        self.assertIsInstance(self.df, pd.DataFrame)
        self.assertGreater(len(self.df), 0)
        self.assertEqual(self.df.index.name, 'date')
    
    def test_data_cleaning(self):
        # Check that extreme values are filtered out
        self.assertLessEqual(self.df['value'].max(), self.df['value'].quantile(0.975))
        self.assertGreaterEqual(self.df['value'].min(), self.df['value'].quantile(0.025))
    
    def test_line_plot_function(self):
        fig = self.draw_line_plot()
        self.assertIsNotNone(fig)
    
    def test_bar_plot_function(self):
        fig = self.draw_bar_plot()
        self.assertIsNotNone(fig)
    
    def test_box_plot_function(self):
        fig = self.draw_box_plot()
        self.assertIsNotNone(fig)

if __name__ == '__main__':
    unittest.main()