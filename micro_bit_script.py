import serial
import csv
import time


ser = serial.Serial()
ser.baudrate = 115200
ser.port = "/dev/tty.usbmodem102" 
ser.open() # Listens to the port that my micro:bit is plugged in to. When lines come through, the code below is executed.

while True:


    line = ser.readline().decode("utf-8", errors="ignore").strip()


    separate = line.split(",") # I have two data points coming in as one line, separated by a comma. This splits them up into a list where I can take the two different values and assign them to the variables (canopy and soil moisture). 

    canopy = int(separate[0]) # "separate[0]" is the value before the comma as it comes in 
    soil_moisture = float(separate[1]) # "separate[1]" is the value after the comma

    soil_moisture = round(soil_moisture, 2)

    with open("microbit_data.csv", "a", newline = "") as file: # This writes the data to my csv file.

        writer = csv.writer(file)
        writer.writerow([canopy, soil_moisture])

    file.close()

