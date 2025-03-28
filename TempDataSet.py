docstring = """ TempDataSet 
    Submitted by [Haadi Khan]
    Submitted:  [3/14/2025]
    This class holds all relevant Temperature data. currently, a basic initializer,
    name assignment, file processor, obtaining total number of temps, and obtaining 
    total number of datasets has been implemented.
    
    additionally, get_summary_statistics() returns the min, max, and avg temperatures
    for all sensors in the dataset currently active. similarly, 
    get_avg_temperature_day_time() returns the average temperature across all sensors
    that were active at a certain day and time.
"""
import math


class TempDataSet:
    """Class for temperature data"""
    # Class attributes
    total_objects = 0

    # initializer method -------------------------------
    def __init__(self):
        """Default Initializer"""
        self._data_set = None
        self._name = "Unnamed"
        TempDataSet.total_objects += 1

    # getter methods -----------------------------------
    @property
    def name(self):
        """returns name of dataset"""
        return self._name


    def get_summary_statistics(self, active_sensors):
        if self._data_set is None:
            return None
        else:
            requested_temps = [temp for data_day, data_time, data_sens, temp in self._data_set
                               if data_sens in active_sensors]

            average = 0.0
            min_temp = float("inf")
            max_temp = float("-inf")
            if requested_temps:
                for temp in requested_temps:
                    average += temp
                    if temp < min_temp:
                        min_temp = temp
                    if temp > max_temp:
                        max_temp = temp

                average /= len(requested_temps)
            else:
                return None

            return min_temp, max_temp, average




    def get_avg_temperature_day_time(self, active_sensors, day, time):
        if self._data_set is None or not active_sensors:
            return None
        else:
            requested_temps = [temp for data_day, data_time, data_sens, temp in self._data_set
                               if data_day == day
                               and data_time == time
                               and data_sens in active_sensors]

            if not requested_temps:
                return None

            average = 0.0
            if requested_temps:
                for temp in requested_temps:
                    average += temp

                average /= len(requested_temps)

            return average




    def get_num_temps(self, active_sensors, lower_bound, upper_bound):
        if self._data_set is None:
            return None
        else:
            return 0


    def get_loaded_temps(self):
        """checks to see if data has been loaded, if so then returns number of samples"""
        if self._data_set is None:
            return None
        else:
            return len(self._data_set)


    @classmethod
    def get_num_objects(cls):
        """returns total number of datasets created"""
        return cls.total_objects

    # setter methods -----------------------------------
    @name.setter
    def name(self, new_name):
        """sets name value if it is a valid string and within 3-20 characters"""
        if len(new_name) < 3 or len(new_name) > 20 or not isinstance(new_name, str):
            raise ValueError
        else:
            self._name = new_name


    def process_file(self, filename):
        """input file data is added to _data_set list"""
        current_file = None

        try:
            current_file = open(filename, 'r')
            self._data_set = []
            for next_line in current_file: # reading file line by line
                line = tuple(next_line.split(","))

                if line[3] == "TEMP": # checking if ReadingType is TEMP

                    # type conversions
                    day = int(line[0])
                    time = math.floor(float(line[1]) * 24)
                    sensor = int(line[2])
                    temp = float(line[4])

                    data_tuple = (day, time, sensor, temp)
                    self._data_set.append(data_tuple) # added data to dataset

            return True

        except FileNotFoundError:
            return False






