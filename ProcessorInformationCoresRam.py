import platform
import psutil

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())

print("Pysical Cores : ", psutil.cpu_count(logical=False))
print("Logical Cores : ", psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("Total RAM : ", RAM.total / (1024 ** 3), "GB")

HDD = psutil.disk_usage("/")

print("Total HDD : ", HDD.total / (1024 ** 3), "GB")
print("Used HDD : ", HDD.used / (1024 ** 3), "GB")
print("Free HDD : ", HDD.free / (1024 ** 3), "GB")

#Battery = psutil.

print("Battery Percentage : ", )