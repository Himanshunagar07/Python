# Two types of modules in python:
# 1. Built-in modules: These are the modules that come pre-installed with Python. You can use them without any additional installation. Examples include `math`, `os`, `sys`, etc.
# 2. External modules: These are the modules that are not included with Python by default. You need to install them separately using package managers like `pip`. Examples include `requests`, `numpy`, `pandas`, etc.
import math
import mymodule
import requests

print(math.sqrt(16))
mymodule.hello()
response = requests.get("https://api.github.com")
print(response.status_code)