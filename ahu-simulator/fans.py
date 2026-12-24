import time
import dampers

fan_speed = 0
def start_fans():
    global fan_speed
    fan_speed = 10 # Example fan speed
    print(f"Fans started at speed {fan_speed}%")
    
def stop_fans():
    global fan_speed
    fan_speed = 0
    print("Fans stopped")


if open_dampers():
    time_start = time.time()
    start_fans()
    while fan_speed < 100 and time.time() - time_start <= 15:
        print(f"Current fan speed: {fan_speed}%")
        time.sleep(1)
        fan_speed += 10  # Simulate fan speed increase
    if fan_speed == 100:
        print("Fans reached full speed within 15 seconds")
    else:
        print("Fans failed to reach full speed within 15 seconds")
        stop_fans()

    
    

