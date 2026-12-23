# Capital Bikeshare Ride Analysis
# When and where do people ride in Washington, D.C.? (March-April 2024)

# ---- Setup ----
import pandas as pd
import plotly.express as px

# Load the data into a dataframe called bike_rides
bike_rides = pd.read_csv('datasets/2024_capital_bikeshare.csv')

# ---- Task 1: Exploring the data ----
bike_rides.head(10)      # preview the first 10 rows
bike_rides.shape         # (862444, 13) -> rows, columns
bike_rides.info()        # data types + missing values
# Missing station names = dockless e-bikes that don't end at a station

# ---- Task 2: Station usage ----
# Number of unique starting stations
bike_rides['start_station_name'].nunique()
# 771

# Top 5 most common starting stations
bike_rides['start_station_name'].value_counts().head(5)
# #1 Columbus Circle / Union Station (8,996)

# Top 5 most common ending stations
bike_rides['end_station_name'].value_counts().head(5)

# ---- Task 3: When bikes are needed most ----
# Rides by day of the week (ordered Monday-Sunday)
fig = px.histogram(
    bike_rides,
    x='trip_day',
    title='Number of Rides per Day of the Week',
    category_orders={'trip_day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
                                  'Friday', 'Saturday', 'Sunday']}
)
fig.show()
# Friday highest (~148,938), Monday lowest (~101,730)

# Rides by hour of the day
fig = px.histogram(
    bike_rides,
    x='start_hour',
    title='Number of Rides per Hour of the Day',
    nbins=24
)
fig.show()
# 5 PM peak (~93,224 rides) -> commuters

# ---- Task 4: Member type analysis ----
bike_rides['member_type'].value_counts()
# member 549,216 | casual 313,228

# Longest and shortest rides
max_duration = bike_rides['trip_duration_min'].max()
min_duration = bike_rides['trip_duration_min'].min()
print(f'Longest ride: {max_duration} minutes')    # 1560.0 (26 hours)
print(f'Shortest ride: {min_duration} minutes')   # 1.0

# Median trip duration (better than the mean because of extreme outliers)
bike_rides['trip_duration_min'].median()
# 10.0

# ---- LevelUp: Underused stations ----
# Top 20 least-used starting stations
bike_rides['start_station_name'].value_counts(ascending=True).head(20)

# Proportion of all rides that started at those 20 stations
unpopular_rides_count = bike_rides['start_station_name'].value_counts(ascending=True).head(20).sum()
total_rides_count = bike_rides.shape[0]

proportion = unpopular_rides_count / total_rides_count
print(proportion)
# 0.000118 -> about 0.0118% of rides