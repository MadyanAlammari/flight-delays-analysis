# Flight Delays Analysis & Interactive Dashboard

![Dashboard preview](docs/dashboard-preview.png)

Independent analysis of **5.82M U.S. domestic flight records from 2015**, covering 14 airlines and 322 airports in the source dataset. Built with Python, Pandas, Power BI and Streamlit.

## Business questions
Which airlines and airports experience delays? How do activity volumes vary through the year? What recorded causes contribute to delay minutes, and how do cancellations vary?

## Power BI dashboard
[Open the four-page dashboard PDF](Flight_Delays_Dashboard.pdf):
1. Overview: volume and headline KPIs.
2. Delay analysis: airline, day and time patterns.
3. Deep insights: recorded causes, weather and cancellations.
4. Route and airport performance.

The dataset's size is not an accuracy or business-impact metric. Figures should be interpreted with their filters and denominators.

## Dataset
Download [2015 Flight Delays and Cancellations from Kaggle](https://www.kaggle.com/datasets/usdot/flight-delays) and follow the dataset license.
Place `flights.csv` in `data/` **inside this repository**. `airlines.csv` and `airports.csv` accompany the dataset and the BI work; the Streamlit application currently requires only `flights.csv`.

## Run
Python 3.12 recommended:
```bash
pip install -r requirements.txt
streamlit run Flight.py
```
File paths resolve relative to the application. Missing files and columns produce setup guidance. Flight data is loaded through one cached function, eliminating the earlier duplicate uncached read.

## Streamlit views
Dataset preview and types; missing values; average arrival delay by airline; daily flight counts; mean recorded delay minutes by cause; cancellation breakdown with explicit 0/1 labels.

## Interpretation and limits
- Cause averages exclude missing entries and must not be read as percentages of all flights or total delay attribution.
- Cancellation percentages use all rows with a non-missing cancellation flag.
- Missing arrival delay is not treated as an on-time arrival.
- This is descriptive analysis, not a flight-delay prediction model.
- The full CSV is large; local memory must be sufficient. No hosted full-dataset deployment is claimed.

## Verification
The missing-file path and a small synthetic flight CSV were exercised in Streamlit. This is a runtime smoke test, not a fresh recomputation of the full Kaggle analysis.

## Author
Madyan Alammari · Computer Science, King Abdulaziz University
[LinkedIn](https://www.linkedin.com/in/madyan-alammari/) · [Portfolio](https://madyanalammari.github.io/)

## Power BI dashboard files
- [Download Flights.pbix from Google Drive (319 MB)](https://drive.google.com/file/d/1HoN_2GZ-6rCfypxg4R8YkM4ffdVAaJ6S/view?usp=drivesdk) — open in Power BI Desktop. Hosted externally due to file size.
- [Preview the dashboard as PDF](https://drive.google.com/file/d/1xW2HBC1NagYzwnxTc0oqfLQtYx1nIUXb/view?usp=drivesdk).
