# Tesla Stock Project (Sample)

This beginner-friendly project contains a small synthetic Tesla-like stock dataset and a simple analysis pipeline.

Files:
- tesla_stock_sample.csv : original CSV dataset (60 days)
- tesla_with_indicators.csv : dataset with MA7, MA30, daily changes and signals
- price_ma_plot.png : Close price with MA7 and MA30
- daily_pct_change.png : daily percent change chart
- tesla_analysis.py : runnable analysis script (Python)
- report.txt : short analysis summary

How to run:
1. Unzip the project folder.
2. Make sure you have Python 3.x and pandas, matplotlib installed.
3. Run `python tesla_analysis.py` to regenerate plots using the CSV included.

Notes:
- This dataset is synthetic and meant for learning and demonstration.
- Moving-average crossovers are simplistic indicators and not trading advice.
