# Name: Brian Guadron
# Date: 12/02/2026
# Assignment Number - Module 9.2 Assignment -
#
# Purpose - The purpose is to develop a Python program that connects to pokeapi, retrieve the data, and
# shows the information raw and formatted.
#
# Resource: I use the link on the required materials - Python API Tutorial: Getting Started with APIs: Tutorial, and What is an API? to complete the assignment.
#

# Importing the json and request library
import requests
import json

# Sending a Get request and storing the response
response = requests.get('https://pokeapi.co/api/v2/generation/?limit=2')

# Printing the status code
print(response.status_code)

print()
# Storing the response as python object
pokeapi_data = response.json()
# Printing the raw data
print(pokeapi_data)
print()

# Formatting the response data
pokeapi_formatted_response = json.dumps(pokeapi_data, indent=4)
# Printing the formatted data
print(pokeapi_formatted_response)