import random

print("Ahu simulator starting")

# requirements for evap mode
evap_mode_requirements = {
    "temperature": ">75F",
    "relative_humidity": "<70%",
}

# evap mode thresholds
evap_on_temp = 75
evap_on_rh = 70
evep_off_temp = 72
evap_off_rh = 80

#randomized supply air and supply air relative humidity
sa_temp = 75 + random.uniform(-10, 10)
sa_rh = 70 + random.uniform(-10, 15)

# function to update evap mode based on thresholds
def update_evap_mode(evap_on, sa_temp, sa_rh):
    if sa_temp > evap_on_temp and sa_rh < evap_on_rh:
        evap_on = True
    elif sa_temp < evep_off_temp or sa_rh > evap_off_rh:
        evap_on = False
    return evap_on

# startup
evap_on = False
evap_on = update_evap_mode(evap_on, sa_temp, sa_rh)







