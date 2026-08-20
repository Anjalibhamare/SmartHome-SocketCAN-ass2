# Smart Home Automation Using SocketCAN

## Overview
A distributed Smart Home Automation system implemented using multiple software ECUs communicating through SocketCAN.

## ECUs
- Sensor ECU
- Controller ECU
- Actuator ECU
- Diagnostic ECU
- HMI

## Functions
- Door monitoring
- Motion monitoring
- Automatic lighting
- Security alarm
- Door locking
- Energy monitoring
- Fault detection

## CAN Interface
vcan0

## CAN Messages
0x100 - Door Status
0x101 - Motion Status
0x102 - Energy
0x103 - Ambient Light
0x200 - Light Command
0x201 - Alarm Command
0x202 - Door Lock Command
0x300 - Fault Status
0x301 - System Status

## Testing
- Normal operation
- Missing sensor message
- Invalid sensor value
- ECU recovery
- End-to-end communication

## Execution
Run each ECU in a separate terminal:

python3 sensor_ecu.py
python3 controller_ecu.py
python3 actuator_ecu.py
python3 diagnostic_ecu.py
python3 smart_home_hmi.py
