# Inferno Watch (leaving cert project)

## Description:
Inferno watch is an early warning forest fire detection tool that uses an embedded system (a micro:bit) for simulated/local data and a weather API for open source data to calculate the fire risk for * anywhere in the world *. 

(*) It's important to note that this fire risk is not completely calculated on the users choice of location. The idea is to simulate having an embedded system in each of these locations outputting local data to the users area. As I only have a single micro:bit, it can be assumed the data is coming in locally from the users location (i.e Sydney, Australia) but in reality, it is only coming from a single micro:bit attched by USB.

## Tech Stack

### Embeded system:
* My system uses a micro:bit V2 which sends and recieves data from my python program.
* The logic is written through Microsoft makecode which is a "Scratch like"/wizzy-wig coding IDE where logic is written using their built in blocks (I wasn't a fan of this type of development)
- *embedded system (micro:bit) code* https://makecode.microbit.org/_HEhFv9Hvj4ye

*<div style = "text-align:center;"><span>figure 1 - micro:bit logic flowcharts</span></div>*
<img src="imgs/make_code_flowcharts.png" width="700" height="500">


### Backend:
* My backend is written purely in python where all the logic is contained. My program is split into three main files:
    - **api.py:** This script contains a function that calls a weather API for data to be used later in the program.
    
    - **micro_bit_script.py:** This recieves data from the micro:bit via USB serial and writes that data to micro_bit_data.csv

    - **app.py:** This is the main script that reads the local data in the csv and calls on the weather data function in api.py to recieve the neccisary data to caluculate the local fire risk and display it on the terminal. 
    
### Architecture:
*<div style = "text-align:center;"><span>figure 2 - sequence diagram of system</span></div>*
<img src="imgs/architecture.png" width="700" height="500">
<br>

## Program flow:
 - The user runs micro_bit_script.py which begins recieving data from the micro:bit through USB serial. The micro:bit sends the local light level (simulating the forests canopy cover) and the local soil mositure level (simulating the moisture of the forest floor). These values begin streaming and get stored in microbit_data.csv to be used later.

 - While this is taking place, the user runs app.py which asks for the location of their choosing. When inputted, a weather API is called with the users location as an argument and a dictionary of weather data is returned. This data includes the temperature, wind and 7 day percipitation for that area. 

 - After the external data has been gathered, the local (micro:bit) data and weather API data is fed into my algorithm that generates the current fire risk for that area based on all the above variables. The risk is displayed to the teriminal and styled using the "rich" library.

 *<div style = "text-align:center;"><span>figure 3/4 - Risk calculation algorithm</span></div>*
<img src="imgs/algorithm-pt-1.png" width="550" height="600">
<img src="imgs/algorithm-pt-2.png" width="550" height="600">



aligning to the project brief, I also created two "what if" scenarios where values that were being passed as arguments to my fire risk function were changed, thus changing the outputted risk.

I was also tasked on creating an "adaptive system" and therefore created a listener on makecode that reads the risk my python file sends it, and desplays a risk warning on the micro:bit itself making the system fully adaptive.

*<div style = "text-align:center;"><span>figure 3 - micro:bit listener</span></div>*
<img src="imgs/make-code.png" width="650" height="600">