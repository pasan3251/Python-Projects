# Dicctionaries have key:value pairs

monthConversions = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March",
    "Apr": "April",
    "May": "May",
    "Jun": "June",
    "Jul": "July",
    "Aug": "August",
    "Sep": "September",
    "Oct": "October",
    "Nov": "November",
    "Dec": "December",   
}

print(monthConversions["Nov"])  # Output: November
print(monthConversions.get("Dec"))  # Output: December
print(monthConversions.get("Luv", "Not a valid key"))  # Output: Not a valid key 