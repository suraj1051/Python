import platform
import psutil

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())

print("Pysical Cores : ", psutil.cpu_count(logical=False))
print("Logical Cores : ", psutil.cpu_count(logical=True))
