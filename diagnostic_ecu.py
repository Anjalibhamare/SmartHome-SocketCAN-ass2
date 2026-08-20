import can
import time
from logger import log_event

bus = can.interface.Bus(channel="vcan0", interface="socketcan")

last_sensor = time.time()
timeout_reported = False

print("Diagnostic ECU started")

while True:
    msg = bus.recv(timeout=1)

    if msg:
        if msg.arbitration_id in [0x100, 0x101, 0x102, 0x103]:
            last_sensor = time.time()
            timeout_reported = False

            # Invalid Energy detection
            if msg.arbitration_id == 0x102:
                energy = int.from_bytes(msg.data, "big")

                if energy > 500:
                    print("FAULT: Invalid Energy Value")
                    log_event(f"FAULT: Invalid Energy Value ({energy} W)")

            # Invalid Ambient Light detection
            if msg.arbitration_id == 0x103:
                light = int.from_bytes(msg.data, "big")

                if light > 1000:
                    print("FAULT: Invalid Ambient Light")
                    log_event(f"FAULT: Invalid Ambient Light ({light} lux)")

    # Missing Sensor ECU detection
    if time.time() - last_sensor > 3 and not timeout_reported:
        print("WARNING: Sensor ECU Timeout")
        log_event("WARNING: Sensor ECU Timeout")
        timeout_reported = True

