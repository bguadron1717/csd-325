# Name: Brian Guadron
# Date: 11/28/2026
# Assignment Number - Module 7.2 Assignment - Test Cases
#
# Purpose - The purpose is to develop a Python program to test the city country function. The test makes sure it returns
# the expected city and country values
#
# Resource: I use the link on the required materials - unittest - Unit testing framework and Chapter 11 in the Python Crash Course text to complete the assignment.
#

# Imported the unittest library
import unittest

# Imported the city country function from the city functions file
from city_functions import city_country

# Created a class that uses the unittest library to test the city country function
class CityFunctionsTest(unittest.TestCase):
    def test_city_country(self):
        test_result = city_country("Madrid", "Spain")
        self.assertEqual(test_result, "Madrid, Spain")

