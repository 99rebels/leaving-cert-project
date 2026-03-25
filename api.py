import requests
from datetime import date, timedelta



# The main reason for the function here is to be able to call and run the script from a different file and with a user inputted location for dynamic results
def weather_data(location):# This location is the argument for the function and will be the user inputted location (see app.py)

    API_KEY = "be361c6413c44f03838113419262001"
    base_url = "http://api.weatherapi.com/v1"
    key = API_KEY


    today = date.today() #https://www.30secondsofcode.org/python/s/days-ago-days-from-now-add-subtract-dates/ This video helped me with the date maths

     
    seven_day_precip = 0
    for i in range(7): # This loop allows me to get a 7 day, total precipitation for the user given locaion which will be used to more accurately calculate the fire risk index.
                        # for every iteration, I call the API with one day prior using the datetime library. It begins with todays date, and stops from 7 days in the past (i.e a week ago). Every day it adds that days total precipitation on to a total "seven_day_precip" tally.

        url = base_url + "/history.json" + "?key=" + key +"&q=" + location + "&dt=" + str(today - timedelta(i)) # This is the base URL I will use to call the API. The video linked above helped me with the date-math
        response = requests.get(url) 
        data = response.json()
        forecast = data["forecast"]
        forecast_day = forecast["forecastday"] # This is the main dictionary I will be using to get my variables for my calculations for the risk index. There are loads here but I only need a few.

        if i == 1: # this conditional is to get the conditions (if its cloudy or not). I cannot get cloud cover from looking at the overall day output from the API (i.e max temp for that day, see below) as it does not exist. The only way to get cloud cover and thus "conditions" is by accessing the first hour of the day past. The conditonal also allows me to check the cloud cover once.
            forecast_day = forecast_day[0]
            day_hour = forecast_day["hour"]
            hour_one = day_hour[0]

            if hour_one["cloud"] > 50: # The condition will be used in the calculations for the fire risk index
                condition = "cloudy"
            else:
                condition="sunny"

        else:
            forecast_day = forecast_day[0] # This is the overall weather for the day where I get the total precip and my "maxtemp" and "maxwind" values for the calculation
            day = forecast_day["day"]  
            total_precip = day["totalprecip_mm"] # this was the only way I could think to get the "totalprecip_mm" value in the dictionary. Due to it being many "layers" (dictionaries and lists within dictionaries and lists) I had to go into each one, assigning them to a variable to then go further. I'm sure theres a better way to do this. I had to do the same for the code above. Its the only way to get to the values that I need.

            seven_day_precip += float(total_precip)

    seven_day_precip = round(seven_day_precip, 1) # rounds the precipitation to 1 decimal place. I was getting some crazy decimals occasionally.

    weather_dict = {"temperature": float(day["maxtemp_c"]), "wind": float(day["maxwind_kph"]), "condition":condition, "seven_day_precip":seven_day_precip}
    # weather_dict allows me to pass through and access my desired data from the API simply. If this wasn't the case I would probably have to return each variable on its own which is pretty bad practice and could cause bugs.

    return weather_dict

