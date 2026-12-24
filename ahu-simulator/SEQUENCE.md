# Startup 
Unit enabled -> Dampers open.
If dampers not proven open in 60 seconds, stop the unit and send alarm.
When dampers proven open, start supply fans.
If fan status not proven in 15seconds, stop the unit and send alarm.

# Evap cooling
When SA >75F and RH <70%, enable evap mode.
Disable evap mode when SA <72F or RH >80%.
Stay in each mode for at least 10 minutes to prevent cycling, unless a safety trips.
Open fill valve until sump reaches high level alarm, close fill valve and send alarm.
When airflow and sump level proven, start pump.
If pump status not proven in 10 seconds, stop pump and send alarm.
Modulate face and bypass dampers to hold SA at 75F.
If SA >80F for 8min, send alarm.
Stop the pump on low sump level, loss of airflow, SA <60F, motor overload, or SA humidity >80%.