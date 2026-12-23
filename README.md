# Capital Bikeshare Ride Analysis

**Tools:** Python · pandas · Plotly

## Question
When and where do people ride Capital Bikeshare in Washington, D.C., and where is the system underused?

## What I did
1. Loaded ~862,000 rides (March–April 2024) into a pandas DataFrame
2. Explored the data with `.shape` and `.info()` and investigated missing station names (dockless e-bikes)
3. Ranked stations with `.value_counts()`
4. Built Plotly charts of rides by **day of week** and **hour of day**
5. Compared **member** vs. **casual** riders
6. Checked extreme trip lengths and chose the **median** over the mean
7. Found the least-used stations and their share of total rides

## Key findings
- **771** starting stations; busiest is **Columbus Circle / Union Station** (~9,000 rides)
- **Friday** is the busiest day (~149K rides); **Monday** the slowest (~102K)
- **5 PM** is the peak hour (~93K rides), so riders are mostly **commuters**
- **Members take ~64%** of rides, casual riders ~36%
- Trip lengths range from 1 minute to 26 hours, so the **median (10 min)** better describes a typical trip
- The **20 least-used stations** account for only **~0.01%** of rides

## Recommendations
- Add e-bike zones in hilly, low-usage areas to make longer trips practical
- Place stations near Metro and bus hubs to make the "last mile" easier
- Rebalance bikes ahead of the 5 PM commuter peak

## Files
- `bikeshare_analysis.py`: full analysis code


