import can
import time

bus = can.interface.Bus(channel="vcan0", interface="socketcan")

door = 0
motion = 0
energy = 0
light = 0

print("Controller ECU started")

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
            light = int.from_bytes(msg.data, "big")

        # Automatic lighting
        light_command = 1 if motion and light < 300 else 0

        # Alarm if door opens while motion is detected
        alarm_command = 1 if door and motion else 0

        # Lock door when closed
        lock_command = 1 if door == 0 else 0

        bus.send(can.Message(
            arbitration_id=0x200,
            data=[light_command]
        ))

        bus.send(can.Message(
            arbitration_id=0x201,
            data=[alarm_command]
        ))

        bus.send(can.Message(
            arbitration_id=0x202,
            data=[lock_command]
        ))

        print(
            f"Door={door} Motion={motion} "
            f"Energy={energy}W Light={light}lux | "
            f"LightCmd={light_command} "
            f"Alarm={alarm_command} "
            f"Lock={lock_command}"
        )

        time.sleep(0.1)
