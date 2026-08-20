import can

bus = can.interface.Bus(channel="vcan0", interface="socketcan")

light = 0
alarm = 0
lock = 0

print("Actuator ECU started")

while True:
    msg = bus.recv(timeout=1)

    if msg:
        if msg.arbitration_id == 0x200:
            light = msg.data[0]

        elif msg.arbitration_id == 0x201:
            alarm = msg.data[0]

        elif msg.arbitration_id == 0x202:
            lock = msg.data[0]

        print(
            f"Light={'ON' if light else 'OFF'} | "
            f"Alarm={'ON' if alarm else 'OFF'} | "
            f"Door={'LOCKED' if lock else 'UNLOCKED'}"
        )

