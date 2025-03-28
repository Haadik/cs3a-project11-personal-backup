from TempDataSet import TempDataSet

docstring = """ DisplayTable 
    Submitted by Haadi Khan
    Submitted:  3/29/25
    This project creates a simple menu with 7 different functions. currently,
    file processing and changing filter states are implemented.

    sensor_list and active_sensors track what sensors exist and which ones are 
    currently active. sensor_list is a list of tuples while active_sensors is a 
    list of integers. 
    
    sort_sensor_list() sorts sensors by user specification (room number, room name,
    or sensor number).
    
    print_filter prints all the sensors in sensor list while displaying which ones
    are active.
    
    change_filter() allows the user to change the state of the sensors from (active/
    inactive). This function also updates active_sensors.
    
    new_file() allows the user to input the name of a file in the computer directory,
    calling the TempDataSet call function process_file() which fills a new TempDataSet
    object's _data_set list with values from said file. Currently, only ReadingTypes of
    TEMP type are processed.
    
    choose_units() allows for the user to choose their preferred units, while 
    convert_units() is used by functions to account for the user change.
    
    print_summary_statistics() shows the user the minimum, maximum, and avg temperature
    for all active sensors for the current loaded dataset.
    
    print_temp_by_day_time() creates a graph displaying the average temp at every hour in day
    during the week of the dataset inputted. If there is no dataset, the user is informed.
"""

from fractions import Fraction

# Constants
DAYS = {
    0: "SUN",
    1: "MON",
    2: "TUE",
    3: "WED",
    4: "THU",
    5: "FRI",
    6: "SAT"
}

HOURS = {
    0: "Mid-1AM  ",
    1: "1AM-2AM  ",
    2: "2AM-3AM  ",
    3: "3AM-4AM  ",
    4: "4AM-5AM  ",
    5: "5AM-6AM  ",
    6: "6AM-7AM  ",
    7: "7AM-8AM  ",
    8: "8AM-9AM  ",
    9: "9AM-10AM ",
    10: "10AM-11AM",
    11: "11AM-NOON",
    12: "NOON-1PM ",
    13: "1PM-2PM  ",
    14: "2PM-3PM  ",
    15: "3PM-4PM  ",
    16: "4PM-5PM  ",
    17: "5PM-6PM  ",
    18: "6PM-7PM  ",
    19: "7PM-8PM  ",
    20: "8PM-9PM  ",
    21: "9PM-10PM ",
    22: "10PM-11PM",
    23: "11PM-MID ",
}

# Global Variables
current_unit = 0

UNITS = {
    0: ("Celsius", "C"),
    1: ("Fahrenheit", "F"),
    2: ("Kelvin", "K")
    }


def print_filter(sensor_list, active_sensors):
    """prints all sensors, displaying which ones are active"""
    sensor_string = ""
    for i in range (0, len(sensor_list)):
        is_active = False
        sensor_string = str(sensor_list[i][0]) + ": " + sensor_list[i][1]

        for k in range(0, len(active_sensors)):
            if sensor_list[i][2] == active_sensors[k]:
                is_active = True

        if is_active:
            sensor_string += " [ACTIVE]"

        print(sensor_string)


def change_filter(sensor_list, active_sensors):
    """upon user input, changes a sensor in sensor_list to active/inactive"""
    sensors = {}
    for i in range (0, len(sensor_list)):
        # key = room number, value = sensor number
        sensors[str(sensor_list[i][0])] = sensor_list[i][2]

    print(f"\033[1msensors = {sensors}\033[0m")

    x_called = False
    while not x_called:
        print("Printing filtered sensor list.")
        print_filter(sensor_list, active_sensors)
        print()
        user_input = input("Type the sensor number to toggle (e.g.4201) or x to end: ")

        if user_input != "x":
            room_exists = False
            for i in range (0, len(sensor_list)):
                # checking if entry is a valid room
                if user_input == sensor_list[i][0]: # this works
                    # entry is a valid room
                    print(f"Room {user_input} found {sensor_list[i][2]} in list.")
                    room_exists = True
                    sensor_active = False
                    for k in range (0, len(active_sensors)):
                        # checking if sensor is active or not
                        sensor_number = sensor_list[i][2]

                        if sensor_number == active_sensors[k]:
                            # sensor is active, deactivating
                            sensor_active = True
                            del active_sensors[k]
                            break

                    if not sensor_active:
                        # sensor is inactive, activating
                        for j in range(len(active_sensors)):
                            # loop to add sens num to active_sensors while maintaining sort order
                            if sensor_list[i][2] < active_sensors[j]:
                                active_sensors.insert(j, sensor_list[i][2])
                                break
                        else:
                            active_sensors.append(sensor_list[i][2])

            if not room_exists:
                # entry is not a valid room
                print(f"\033[1mInvalid sensor {user_input}. Please try again\033[0m")

        else:
            x_called = True


def test_sensor_setup(sensor_list, active_sensors):
    print("\nTesting sensor_list length:")
    if len(sensor_list) == 6:
        print("Pass")
    else:
        print("Fail")

    print("Testing sensor_list content:")
    rooms_list = [i[0] for i in sensor_list]
    descriptions_list = [i[1] for i in sensor_list]
    if "4213" not in rooms_list or "Out" not in rooms_list:
        print("Fail - something is wrong with the room numbers")
    elif "Foundations Lab" not in descriptions_list:
        print("Fail - something is wrong with room descriptions")
    else:
        print("Pass")

    print("Testing active_sensors length:")
    if len(active_sensors) == 6:
        print("Pass")
    else:
        print("Fail")

    print("Testing active_sensors content:")
    if sum(active_sensors) == 20:
        print("Pass")
    else:
        print("Fail")


def sort_sensor_list(list_to_sort, key = 0):
    """Sorts list of tuples, can be sorted by different indexes of the tuple"""
    sorted_list = list_to_sort.copy()

    if key <= 2: # makes sure key is valid for tuples
        for i in range(0, len(sorted_list)): # outer loop, iterates through unsorted loop
            temp = sorted_list[i]
            current_index = i

            while current_index > 0 and sorted_list[current_index - 1][key] > temp[key]:
                # if index isn't in correct place, checks with every position in sorted
                # portion of loop until correct position is found
                sorted_list[current_index] = sorted_list[current_index - 1]
                current_index-= 1

            sorted_list[current_index] = temp

    return sorted_list


def print_header():
    print("STEM Center Temperature Project")
    print("Haadi Khan")


def converts_units(celsius_value, units):
    """Convert Units from project 2"""
    if units == 0:  # No conversion, returns inputted Celsius value
        return celsius_value
    elif units == 1:  # Converts to Fahrenheit
        return celsius_value * Fraction(9, 5) + 32
    elif units == 2:  # Converts to Kelvin
        return celsius_value + 273.15


def print_menu():
    """prints the UI of the menu user will interact with"""
    print("Main Menu\n---------")
    print("1 - Process a new data file")
    print("2 - Choose units")
    print("3 - Edit room filter")
    print("4 - Show summary statistics")
    print("5 - Show temperature by date and time")
    print("6 - Show histogram of temperatures")
    print("7 - Quit")


def new_file(dataset):
    """Open a new file"""
    filename = input("Please enter the path and file name of the new dataset: ")
    if dataset.process_file(filename):
        print(f"Loaded {dataset.get_loaded_temps()} samples.")

        name_valid = False
        while not name_valid:
            new_name = input("Enter a name for this file. Name must be between 3 and 20 letters: ")
            try:
                dataset.name = new_name
                name_valid = True
            except ValueError:
                print("Name length is invalid. Please try again.")
    else:
        print("File not found.")


def choose_units():
    """Allows user to choose preferred units from a set of options"""
    global current_unit

    # UI elements
    print(f"Current units in {UNITS[current_unit][0]}.")

    input_valid = False

    while not input_valid:
        try:
            print("Choose new units:")
            for (key, value) in UNITS.items():
                print(f"{key} - {value[0]}")
            print("Which unit? [Enter 0, 1, or 2]")

            user_choice = int(input())

            if user_choice in UNITS:
                current_unit = user_choice
                input_valid = True
            else:
                print("Please choose a unit from the list.")
        except ValueError:
            print("Error: Invalid input. Enter a number only.")


def print_summary_statistics(dataset, active_sensors):
    """Display min, max, and avg of the data collected."""
    summary = dataset.get_summary_statistics(active_sensors)
    unit_type = UNITS[current_unit][1]

    if not summary:
        print("Please load data file and make sure at least one sensor is active.")
    else:
        print(f"Summary statistics for {dataset.name}")
        print(f"Minimum Temperature: {round(converts_units(summary[0], current_unit), 2)} {unit_type}")
        print(f"Maximum Temperature: {round(converts_units(summary[1], current_unit), 2)} {unit_type}")
        print(f"Average Temperature: {round(converts_units(summary[2], current_unit), 2)} {unit_type}")


def print_temp_by_day_time(dataset, active_sensors):
    """Displays temperature by date and time."""
    if dataset.get_loaded_temps():
        # UI elements
        print(f"Average Temperatures for {dataset.name}")
        print(f"Units are in {UNITS[current_unit][0]}")

        print ("             " + "   ".join(DAYS[i] for i in range(7)))

        for key_h in HOURS:
            row = f"{HOURS[key_h]} "

            for key_d in DAYS:
                avg_temp = dataset.get_avg_temperature_day_time(active_sensors, key_d, key_h)

                if avg_temp is None:
                    row += "   ---"
                else:
                    row += "  " + f"{converts_units(avg_temp, current_unit):4.1f}"
            print(row)
    else:
        print("Error: No dataset loaded. Please load a dataset then try again.")




def print_histogram(dataset, active_sensors):
    """print histogram"""
    print("Called print_histogram() function.")




def main():
    sensor_list = [("4213", "STEM Center", 0),
                   ("4201", "Foundations Lab", 1),
                   ("4204", "CS Lab", 2),
                   ("4218", "Workshop Room", 3),
                   ("4205", "Tiled Room", 4),
                   ("Out", "Outside", 10)]

    active_sensors = [i[2] for i in sensor_list]

    # Provides a sorted list of sensors by room number.
    sorted_by_room = sort_sensor_list(sensor_list)
    print(f"sensors by room number {sorted_by_room}")
    print(f"active_list is {active_sensors}\n")

    # Create an object of type TempDataSet
    current_set = TempDataSet()

    print_header()


    quit_called = False

    while not quit_called:
        try:
            print()
            print_menu()
            print(f"the current temperature is "
                  f"{current_set.get_avg_temperature_day_time(active_sensors, 5, 7)}")
            user_input = int(input("Enter [1-7] for the menu option you would like to select: "))

            if 1 <= user_input <= 7:  # handles valid input
                if user_input == 1:
                    # process file
                    new_file(current_set)
                if user_input == 2:
                    # choose units
                    choose_units()
                if user_input == 3:
                    # change filter
                    change_filter(sorted_by_room, active_sensors)
                if user_input == 4:
                    # print summary statistics
                    print_summary_statistics(current_set, active_sensors)
                if user_input == 5:
                    # print temp based on daytime
                    print_temp_by_day_time(current_set, active_sensors)
                if user_input == 6:
                    # print histogram
                    print_histogram(None, None)
                if user_input == 7:
                    # quit
                    print("Thank you for using the STEM Center Temperature Project")
                    quit_called = True
            else:  # handles invalid ints
                print("Invalid selection.")

        except ValueError:  # handles invalid non-ints
            print("Error: Invalid input. Enter a number only.")

    # TODO: When user chooses to show temperatures by day and time, call
    #       print_temp_by_day_time() by passing in current dataset and active_sensors.


if __name__ == '__main__':
    main()
