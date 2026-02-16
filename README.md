# Hyperloop
The application for GUI vertiical. 
# 🚀 Hyperloop Command Center

A comprehensive Streamlit dashboard for monitoring and managing Hyperloop transportation pods with real-time weather integration and performance analytics.

## Overview

The Hyperloop Command Center is an interactive web application that provides real-time monitoring, weather-based speed recommendations, vehicle comparisons, and energy-saving insights for next-generation transportation systems.

## Features

### 1. **Pod Tracker** 📊
- View all pods in the system with their current status
- Filter pods by operational status
- Sort vehicles by speed or battery level
- Real-time metrics for total pods and active vehicles
- Display average speed and battery levels

### 2. **Weather Information** 🌤️
- Real-time weather data integration via OpenWeatherMap API
- Weather-based speed recommendations for different conditions:
  - Clear weather: Normal speed
  - Clouds: 80% speed reduction
  - Fog: 60% speed reduction
  - Rain: 33.4% speed reduction
  - Snow: 50% speed reduction
  - Thunderstorm: 30% speed reduction
- Temperature display in Celsius
- Visual weather icons

### 3. **Comparison Chart** 📈
- Side-by-side comparison of two vehicles
- Compare speed or battery levels
- Interactive bar charts with color coding
- Prevents invalid comparisons (same vehicle)

### 4. **Energy Tips** 💡
- Dynamic energy-saving tips
- Adjustable number of tips (1-10)
- Fetched from external API

### 5. **Fun Facts** 🎲
- Random interesting facts in the sidebar
- Refreshable on-demand

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Required Libraries

```bash
pip install streamlit pandas numpy plotly requests
```

Or use the requirements file:

```bash
pip install -r requirements.txt
```

### Requirements.txt
```
streamlit
pandas
numpy
plotly
requests
```

## Setup

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd Hyperloop
   ```

2. **Prepare your data**
   - Create a CSV file named `Hyperloop.csv` with the following columns:
     - `Vehicle`: Vehicle identifier
     - `status`: Operational status (e.g., "Operational", "Maintenance")
     - `speed`: Speed in km/h
     - `battery_level`: Battery percentage (0-100)
   
   - Update the file path in the code (line 36):
     ```python
     os.chdir(r"/YOUR/PATH/HERE")
     ```

3. **Configure OpenWeatherMap API**
   - Sign up for a free API key at [OpenWeatherMap](https://openweathermap.org/api)
   - Replace the API key in the code (line 97):
     ```python
     api_key="YOUR_API_KEY_HERE"
     ```

## Usage

### Running the Application

```bash
streamlit run hyperloop.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

### Using the Dashboard

1. **Uploading Data**
   - Use the sidebar file uploader to upload your own CSV file
   - Or let it use the default `Hyperloop.csv` file

2. **Pod Tracker Tab**
   - Select status filters from the multiselect dropdown
   - Choose sorting criteria (speed or battery level)
   - View the filtered and sorted data table

3. **Weather Information Tab**
   - Select a vehicle from the dropdown
   - Enter a city name
   - View recommended speed based on current weather conditions

4. **Comparison Chart Tab**
   - Select two different vehicles
   - Choose comparison metric (speed or battery level)
   - Analyze the bar chart visualization

5. **Energy Tips Tab**
   - Adjust the slider to select number of tips (1-10)
   - Read energy-saving recommendations

## Data Format

### Sample CSV Structure

```csv
Vehicle,status,speed,battery_level
Pod-001,Operational,800,85
Pod-002,Maintenance,0,45
Pod-003,Operational,750,92
```

## API Integration

### OpenWeatherMap API
- **Endpoint**: `http://api.openweathermap.org/data/2.5/weather`
- **Purpose**: Fetch real-time weather data for speed recommendations
- **Response**: JSON containing temperature, weather conditions, and descriptions

### JSONPlaceholder API
- **Endpoint**: `https://jsonplaceholder.typicode.com/posts`
- **Purpose**: Fetch energy-saving tips
- **Response**: Array of post objects with titles

### Useless Facts API
- **Endpoint**: `https://uselessfacts.jsph.pl/random.json?language=en`
- **Purpose**: Display random interesting facts
- **Response**: JSON containing random fact text

## Customization

### Changing the Background
Modify the background image URL in the CSS (line 14):
```python
background-image: url("YOUR_IMAGE_URL_HERE");
```

### Adjusting Weather Speed Factors
Modify the speed reduction factors in the `weather_info()` function (lines 106-142)

### Changing Color Schemes
Update Plotly chart colors in the `comparision_chart()` function

## Project Structure

```
hyperloop-dashboard/
│
├── hyperloop.py          # Main application file
├── Hyperloop.csv         # Sample data file
├── README.md            # This file
└── requirements.txt     # Python dependencies
```

## Troubleshooting

### Common Issues

1. **File Not Found Error**
   - Ensure the CSV file path is correct
   - Check that `Hyperloop.csv` exists in the specified directory

2. **API Key Errors**
   - Verify your OpenWeatherMap API key is valid
   - Check internet connectivity

3. **City Not Found**
   - Ensure correct spelling of city names
   - Try major cities if having issues

4. **Module Import Errors**
   - Reinstall required packages: `pip install -r requirements.txt`

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Background image from [Unsplash](https://unsplash.com/)
- Weather data from [OpenWeatherMap](https://openweathermap.org/)
- Icons from [Flaticon](https://www.flaticon.com/)
- Sample API data from [JSONPlaceholder](https://jsonplaceholder.typicode.com/)

## Contact

For questions or support, please open an issue in the repository.

---

**Note**: This is a demonstration/educational project. For production use, implement proper error handling, security measures, and API key management (environment variables).
