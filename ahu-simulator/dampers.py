import time
sa_setpoint = 75.0
sa_temp = 75
sa_rh = 50  # Example relative humidity
incoming_air_temp = 70.0  # Example incoming air temperature
incoming_air_rh = 50  # Example incoming air relative humidity
def dampers_pid_controller(sa_setpoint, sa_temp, kp, ki, kd, previous_error, integral, dt):
    error = sa_temp - sa_setpoint
    integral = max(0, min(1, integral + ki * error * dt))
    derivative = (error - previous_error) / dt
    output = kp * error + integral + kd * derivative
    output = max(0, min(1, output))  # puts output to a 0-100 range
    return output, error, integral

def main():
    setpoint = 100  # Desired setpoint
    sa_temp = 0  # Initial process variable
    kp = 1.0  # Proportional gain
    ki = 0.1  # Integral gain
    kd = 0.05  # Derivative gain
    previous_error = 0
    integral = 0
    dt = 0.1  # Time step

def set_damper_position(temp, rh):
    if incoming_air_temp > 75 and incoming_air_rh <50:
        face = (incoming_air_temp - sa_setpoint) / (incoming_air_temp - sa_temp)
    else:
        face = 0
    bypass = 1 - face
    return face, bypass

face, bypass = set_damper_position(incoming_air_temp, incoming_air_rh)

def proven_open(damper_position):
    return damper_position >= 5 #percent


def open_dampers():
    damper_position = face
    time_start = time.time()
    while not proven_open(damper_position):
        if time.time() - time_start > 60:
            print("Alarm: dampers not proven open, unit stopped")
            return False
        print(f"Damper opening: {damper_position}%")
        time.sleep(1)  # Simulate time for damper to open
        damper_position += 1  # Simulate damper opening incrementally
    print("Damper proven open")
    return True

    
    
