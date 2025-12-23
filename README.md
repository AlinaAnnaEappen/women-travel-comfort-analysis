# Women Travel Comfort Index & Advisory System (SHEPath)

## Project Overview
This project provides a **pre-travel advisory system for women**. It calculates a **comfort index** for locations based on structured experience ratings from women travelers and generates advisory categories like **Comfortable**, **Moderately Comfortable**, or **Use Caution**. 

Unlike safety apps that focus on emergencies, this system helps women **assess comfort and safety before visiting a place**.

---

## Motivation
Many women travel daily or for leisure, but most safety apps only respond **after incidents occur**.  
There is a lack of **experience-based, pre-travel guidance systems**.  
This project addresses that gap by using **collective perception data** to create a **comfort index**.

---

## Objective
- Aggregate ratings from multiple users for locations.
- Compute **comfort indices** for each location and time of visit.
- Generate **advisory categories** for easy decision-making.
- Visualize trends using charts for **better insights**.

---

## Folder Structure

---

## Technology Stack
- **Python** – main programming language  
- **Pandas** – data manipulation and aggregation  
- **Matplotlib** – data visualization  
- **CSV files** – data storage and exchange  

---

## Data Flow
1. **Collect ratings** from users (`comfort_data.csv`)  
2. **Clean data** to handle missing/invalid values (`comfort_data_cleaned.csv`)  
3. **Compute Comfort Index** per location and time (`location_comfort_index.csv`)  
4. **Generate Advisory** using rule-based classification (`location_advisory.csv`)  
5. **Visualize results** using charts (`avg_comfort_by_location.png`, etc.)

---

## Visualizations

### 1. Average Comfort Index by Location
![Average Comfort Index](data/avg_comfort_by_location.png)  

Shows which locations are perceived as more comfortable based on aggregated user ratings.

---

### 2. Day vs Night Comfort Comparison
![Day vs Night Comfort](data/day_night_comfort.png)  

Highlights comfort differences between day and night visits.

---

### 3. Comfort Advisory Distribution
![Advisory Distribution](data/advisory_distribution.png)  

Shows the percentage of locations categorized as *Comfortable*, *Moderately Comfortable*, or *Use Caution*.

---

## How to Run
1. Clone the repository  
2. Install dependencies (if not installed):
```bash
pip install pandas matplotlib


Run scripts in order:

python analysis/data_cleaning.py
python analysis/day4_comfort_index.py
python analysis/day5_advisory_logic.py
python analysis/day6_visualization.py


Check the data/ folder for outputs and charts.


Key Features

Experience-based comfort index

Rule-based advisory categories

Time-of-visit comparison (day/night)

Clear, interactive charts for easy understanding

Future Scope

Add trust scores for users to reduce false reviews

Include real-time location services and travel suggestions

Make a web or mobile app for live advisory

Use larger datasets for more accurate insights

Social Impact

This project empowers women travelers by providing informed pre-travel guidance and enhancing confidence and safety awareness.

Author

Alina Anna Eappen
College of Engineering Chengannur