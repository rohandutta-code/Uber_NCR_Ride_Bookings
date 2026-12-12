# NCR Ride Bookings Analysis

An end-to-end data analytics project on 150,000 ride bookings from India's National Capital Region (NCR) in 2024. The data is cleaned in **Python**, analysed with **SQL**, and presented in an interactive **Power BI** dashboard, with business recommendations to reduce cancellations and improve the completion rate.

<img width="1166" height="657" alt="Screenshot 2026-12-12 142735" src="https://github.com/user-attachments/assets/2e365a20-37ec-4584-afd1-565bd23ea62a" />


## Project Goals

- Clean and prepare raw booking data for analysis
- Understand booking outcomes, demand patterns, payment behaviour and cancellation reasons
- Answer business questions with SQL
- Build a Power BI dashboard for a one-page view of performance
- Recommend actions based on the findings

## Dataset

| Detail | Information |
|---|---|
| File | `ncr_ride_bookings.csv` |
| Records | 150,000 bookings, 21 columns |
| Period | 1 January 2024 to 30 December 2024 |
| Covers | 7 vehicle types, 176 pickup and 176 drop locations |

Key columns: date, time, booking ID, booking status, customer ID, vehicle type, pickup and drop location, Avg VTAT, Avg CTAT, cancellation and incomplete-ride reasons, booking value, ride distance, driver and customer ratings, payment method.

## Tools Used

- **Python** (pandas) for loading, cleaning and exploratory analysis
- **MySQL Workbench** for SQL analysis
- **Power BI Desktop** for DAX measures and the dashboard
- **VS Code** as the code editor

## Workflow

1. **Python (EDA and cleaning):** inspected the data with `describe()`, `info()` and `head()`, standardised column names, dropped three redundant flag columns (21 to 18 columns) and removed stray quote marks from the ID columns.
2. **SQL analysis:** loaded the cleaned data into MySQL (database `uber`, table `data`) and wrote queries for booking status, completion and cancellation rate, vehicle type, payment method, peak hours, cancellation reasons and repeated booking IDs.
3. **Power BI dashboard:** built KPI cards and charts with DAX measures.
4. **Report:** documented the full process and recommendations in a Word report.

## Key Findings

- **62%** of bookings are completed, **25%** are cancelled (18% by drivers, 7% by customers) and **7%** never get a driver.
- Demand has two peaks, around **10 AM** and **6 PM**, with 6 PM the busiest hour (12,397 bookings).
- **Auto** is the most booked vehicle (24.9% of bookings) and **UPI** is the most used payment method (45% of rides with a payment method).
- Driver and customer cancellation reasons are spread almost evenly, so no single cause dominates.
- 1,224 booking IDs appear more than once, each on a different ride.

## Business Recommendations

- Reduce driver cancellations by showing ride details before acceptance and rewarding drivers with low cancellation rates.
- Add driver incentives at the 10 AM and 4 PM to 8 PM peaks to cut unmatched rides.
- Ask customers to confirm the pickup pin and send live ETA updates to reduce customer cancellations.
- Schedule regular vehicle checks to reduce breakdowns and incomplete rides.
- Generate unique booking IDs and report revenue on completed rides only.

## Dashboard Highlights

- KPI cards: Total Bookings, Completion Rate, Cancellation Rate, Total Booking Value, Avg Ride Distance, Avg Driver Rating
- Charts: booking status, vehicle type, hour of day, payment method, monthly trend, driver and customer cancellation reasons

## How to Run

1. Clone the repository.
2. Create a virtual environment and install pandas: `pip install pandas`
3. Run `python python/data_clean.py` (update the CSV path inside the script if needed).
4. Load the cleaned data into MySQL and run `sql/analysis_queries.sql`.
5. Open the `.pbix` file in Power BI Desktop.

## Limitations

Cancellation rates, ratings and fares are nearly identical across vehicle types, hours and weekdays, which suggests the dataset may be simulated. The findings should be checked against real operational data before action.

## Author

**Rohan Dutta**
[LinkedIn](https://linkedin.com/in/rohan-dutta-b03385191) | [GitHub](https://github.com/rohandutta-code)
