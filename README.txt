HOW TO RUN:
Navigate to DisplayTable.py, and RUN.

Project folder:
Haadik-cs3a-project11

Brief description of submitted files:

resources/RUN.txt
    - contains sample output of DisplayTable.py

resources/Temperatures_0806.csv
    - csv file with sensor data utilized by the program.

DisplayTable.py
    - (previously implemented) creates two lists, sensor_list (list of tuples)
      and active_sensors (list of ints). sensor_list contains information of
      every sensor including room number, room name/description, and sensor
      number. active_sensors tracks which sensors are currently on.
    - (previously implemented) Displays a menu with 7 options, then asks user
      to input int 1-7 to access each. 1-6 route to dedicated functions
      (currently stub functions), while 7 quits the program. The program
      continuously asks user input until quit function is called. this program
      can handle invalid inputs, printing error messages informing user to input
      valid input.
    - (previously implemented) sorts sensors in sensor_list based on user
      specification(room number, room name, or sensor number).
    - (previously implemented) if 3 is selected, the user may change the filters
      from active to inactive and vice versa. the program also prints the updated
      sensors to display which are currently active and not active.
    - (previously implemented) if 1 is selected, the user may input a csv file which
      will be processed and relevant values will be inputted into a TempDataSet
      object's _data_set list. User may also provide a name for the newly created
      dataset.
    - (previously implemented) if 2 is selected, the user may change the temperature
      value type to their preferred value, whether that be Celsius, Fahrenheit, or
      Kelvin. if 4 is selected, the minimum temp, maximum temp, and average temp for
      all active sensors in the loaded dataset will be displayed in the users choice
      of temperature units. If there is no dataset or active sensors, the user
      will be notified.
    - if 5 is selected, the user will see a formatted graph of the average temperature
      of all active sensors at every hour in the days of the week the dataset has
      recorded. This assumes the user has loaded a dataset, and if there is none, the
      user is notified that they must load a dataset first before returning to the
      main menu.

TempDataSet.py
    - Class object containing temperature data. Currently can be created
      with a custom name, can process a file, return total number of
      temperatures in a dataset, and can return the total number of datasets
      created within a program utilizing the TempDataSet object. Has some
      additional getter tools utilized by CalculateStatistics that allow for
      temperature values to be processed within certain parameters.

README.txt
    - description of all files in project