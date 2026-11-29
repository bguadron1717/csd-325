# Name: Brian Guadron
# Date: 11/28/2026
# Assignment Number - Module 7.2 Assignment - Test Cases
#
# Purpose - The purpose is to develop a Python function that returns city and country, with population and language as optional parameters
#
#
# Resource: I use the link on the required materials - unittest - Unit testing framework and Chapter 11 in the Python Crash Course text to complete the assignment.
#
# I also used stackoverflow posts to complete the assignment
# stackoverflow url: https://stackoverflow.com/questions/1398164/initialize-a-string-variable-in-python-or-none

# Created the city function that requires city and country parameter. Population and language are optional
def city_country(city, country, population = "", language = ""):
    if population and language:
        return f"{city}, {country} - population {population}, {language}"
    elif population:
        return f"{city}, {country} - population {population}"
    else:
        return f"{city}, {country}"


# Calling the city country function three times. The first one is with the required parameters,
# the second time call it with the optional population and the third time with the optional population and language
print(city_country("Omaha", "United States"))
print(city_country("Milan", "Italy", 1400000))
print(city_country("Madrid", "Spain", 3200000, "Spanish"))