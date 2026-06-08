import serial
import serial.tools.list_ports

print("Available ports:")
for p in serial.tools.list_ports.comports():
    print(f"  {p.device} - {p.description}")

print("\nTrying COM4...")
try:
    s = serial.Serial('COM4', 9600, timeout=1)
    print("WORKING!")
    s.close()
except Exception as e:
    print(f"FAILED: {e}")