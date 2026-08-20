import can

bus = can.interface.Bus(channel="vcan0", interface="socketcan")

door = 0
motion = 0
energy = 0
light_level = 0
light = 0
alarm = 0
lock = 0

print("SMART HOME HMI STARTED")

while True:
    msg = bus.recv(timeout=1)

    if msg:
        if msg.arbitration_id == 0x100:
            door = msg.data[0]
        elif msg.arbitration_id == 0x101:
            motion = msg.data[0]
        elif msg.arbitration_id == 0x102:
            energy = int.from_bytes(msg.data, "big")
        elif msg.arbitration_id == 0x103:
            light_level = int.from_bytes(msg.data, "big")
        elif msg.arbitration_id == 0x200:
            light = msg.data[0]
        elif msg.arbitration_id == 0x201:
            alarm = msg.data[0]
        elif msg.arbitration_id == 0x202:
            lock = msg.data[0]

        print("\033c", end="")
        print("=" * 40)
        print("        SMART HOME SYSTEM")
        print("=" * 40)
        print(f"Door          : {'OPEN' if door else 'CLOSED'}")
        print(f"Motion        : {'YES' if motion else 'NO'}")
        print(f"Ambient Light : {light_level} lux")
        print(f"Energy        : {energy} W")
        print()
        print(f"Light         : {'ON' if light else 'OFF'}")
        print(f"Alarm         : {'ON' if alarm else 'OFF'}")
        print(f"Door Lock     : {'LOCKED' if lock else 'UNLOCKED'}")
        print()
        print("System Status : NORMAL")
        print("=" * 40)

