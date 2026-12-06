# Name: Brian Guadron
# Date: 12/02/2026
# Assignment Number - Module 9.2 Assignment -
#
# Purpose - The purpose is to develop a Python program that connects to an api, retrieve the information about the astronauts, and
# shows the information raw and formatted.
#
# Resource: I use the link on the required materials - Python API Tutorial: Getting Started with APIs: Tutorial, and What is an API? to complete the assignment.
#

# Importing the json and request library
import requests
import json

# Sending a Get request and storing the response
response = requests.get('http://api.open-notify.org/astros')

# Printing the status code
print(response.status_code)

print()
# Storing the response as python object
astros_data = response.json()
# Printing the raw data
print(astros_data)
print()

# Formatting the response data
formatted_response = json.dumps(astros_data, indent=4)
# Printing the formatted data
print(formatted_response)