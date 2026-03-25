from api import weather_data
from rich.console import Console
from rich.panel import Panel
import csv
import serial
import time
# This block reads my environmental variables from my csv (sent from the micro:bit and ammended into a csv in micro_bit_script.py)
# used https://www.youtube.com/watch?v=q5uM4VKywbA (0:00 - 5:00) For some help
with open("microbit_data.csv", "r") as micro_bit_data:
    lines = micro_bit_data.readlines()

    micro_bit_data.close()

    print(lines[-1])
    unsplit = lines[-1]
    split = unsplit.split(",")
    canopy_cover = int(split[0])
    soil_moisture = float(split[1])

    inverse_canopy = float(1-(canopy_cover/225)) #when measuring the percentage canopy in a forest, we have an inverse correlation to light level. For example, if the light getting to the ground is 30%, it is reasonable to believe (for this purpose), that the canopy is therefore 70%. To get the inverse I am taking the value divided by 225 away from 1 (or 100 percent). 
    canopy_percentage = round(inverse_canopy * 100, 1) # I am diving by 225 as that is the max the sensor reads to. By diving the light value by 225 and multiplying it by 100, we get a percentage. This percentage reflects the ratio to the current light getting through to the sensor to the max amount of light (225). So, 50 percent would have a reading of 113 (rounded to a whole number)

    
    soil_moisture_percentage = soil_moisture * 100
    soil_moisture_calibrated = soil_moisture_percentage * 1.5
    
    

location = input("enter a location: ")
weather_dict = weather_data(location) #calling API with location parameter to get relevent weather data depending on user input


# Assigning variables from weather_dict that was returned from weather_data function.
# This makes code easier and more convient when calculating the risk (see below)
temperature = weather_dict["temperature"] 
wind = weather_dict["wind"]
current_conditions = weather_dict["condition"]
seven_day_precip = weather_dict["seven_day_precip"]


canopy_cover = canopy_percentage
soil_moisture = soil_moisture_calibrated

# Logic to calculate the fire risk index

def fire_risk(current_conditions, canopy_cover, seven_day_precip, soil_moisture=soil_moisture, temperature=temperature): #putting calculations in a function makes it more convient for calling and calculating the altered risk for "what if's"
    # "current conditions" was calculated in api.py to be used here. It is a multiplier on the risk index. If current condtions == "cloudy", risk is halved (see below)

    risk = 0
    drought = False

    if soil_moisture > 80 and seven_day_precip > 20:
        return risk
    else:
        if canopy_cover < 30:
            risk += 1
            temperature += 6 #forrest floor temperature will increase if there is more direct sunlight (less canopy)
            soil_moisture -= 10 # forrest floor = more direct sunlight and therrefore, ground will be drier
        if wind > 15:
            risk += 1   
        if wind > 20:
            risk += 1
        if temperature > 20:
            risk += 1
        if temperature > 25:
            risk += 1

        if (soil_moisture < 15 and seven_day_precip < 10) or seven_day_precip == 0:
            drought = True #condition is True if both above are true. Drought multiplies the risk by 2 (risk * 2)
            risk += 4
        else:
            risk += 1

        if drought == True:
            risk = risk * 2
        if current_conditions == "cloudy"  : # This condtional checks the condtions of the area. If its cloudy, the risk divided by 1.3 (i.e a third lower) as it is less likely a fire will start. If it is sunny, the risk is not changed. The condition variable is assigned in the api.py file
            risk = round(risk/1.3, 1)
        return risk


console = Console()

def render(location, weather_dict, risk):

    panel = console.print(Panel
    (
        f"Location: {location}\n"
        f"Temperature: {weather_dict["temperature"]}\n"
        f"Wind: {weather_dict["wind"]} kph \n"
        f"7 Day Preipitation: {weather_dict["seven_day_precip"]}mm\n"
        f"Current Conditions: {weather_dict["condition"]}\n"
        f"\n"
        f"Current Forrest Fire Risk: {risk}",
        title="Fire Risk Warning",
        border_style="blue"))

    return panel

risk = fire_risk(current_conditions, canopy_cover, seven_day_precip) #Calls the fire_risk function to calculate the risk for the user inputted area along with microbit data read from the csv
base_risk = render(location, weather_dict, risk)


def what_if_render(title, location, canopy, seven_day_precip, soil_moisture, risk):
    panel = console.print(Panel(
        f"Location: {location}\n"
        f"Seven Day Precipitation: {seven_day_precip}\n"
        f"Canopy: {canopy}%\n"
        f"Soil Moisture: {soil_moisture}%\n"
        f"Risk: {risk}",
        title=str(title),
        border_style = "red"
    ))
    return panel

# What if 1
# What If canopy cover is half (deforrestation) (ground temperature may increase and soil moisture may decrease)
what_if_canopy_cover = round(canopy_cover / 2, 1) 
what_if_canopy_cover_risk = fire_risk(current_conditions, what_if_canopy_cover, seven_day_precip)

title = "What If 1: Canopy Cover is halfed? (Deforrestation)"
what_if_render(title,location, what_if_canopy_cover, seven_day_precip, soil_moisture, what_if_canopy_cover_risk)


# What if 2
# what If 7 day precipitation is reduced by 50 percent? Could lead to higher liklyhood of droughts. If there is less precipitation, there should be less soil moisture also.
what_if_precip = round(seven_day_precip / 2, 1)
what_if_soil_moisture = round(soil_moisture / 2, 1)
what_if_precip_risk = fire_risk(current_conditions, canopy_cover, what_if_precip, what_if_soil_moisture)

title = "What If 2: Seven day precipitation is 50 percent less? (Higher drought cases?)"
what_if_render(title,location, canopy_cover, what_if_precip, what_if_soil_moisture, what_if_precip_risk)




ser=serial.Serial()
ser.baudrate = 115200
ser.port = "/dev/tty.usbmodem102" 
ser.open()

time.sleep(5)
risk_string = str(risk)
message = f"RISK:{risk_string}\n" #Building up the "risk" string that will be sent to the micro:bit
data = message.encode("utf-8")#encodes the message in bytes as that is how the micro:bit reads data
print(data)


ser.write(data) #writes data to the micro:bit through usb

time.sleep(10)

ser.close()








