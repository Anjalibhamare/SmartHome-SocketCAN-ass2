import can
import time
import random

bus = can.interface.Bus(channel="vcan0", interface="socketcan")

print("Sensor ECU started")

while True:
    door = random.randint(0, 1)
    motion = random.randint(0, 1)
    energy = random.randint(100, 300)
    light = random.randint(100, 800)

    bus.send(can.Message(arbitration_id=0x100, data=[door]))
    bus.send(can.Message(arbitration_id=0x101, data=[motion]))
    bus.send(can.Message(arbitration_id=0x102, data=energy.to_bytes(2, "big")))
    bus.send(can.Message(arbitration_id=0x103, data=light.to_bytes(2, "big")))

    print(f"Door={door} Motion={motion} Energy={energy}W Light={light}lux")

    time.sleep(0.5)
