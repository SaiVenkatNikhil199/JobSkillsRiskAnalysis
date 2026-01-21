
from configparser import ConfigParser

class ConfigReader:
    
    def __init__(self):
        '''
        Method Name : __init__
        Author Name : Vivek Kasala
        Description : Initializes the ConfigParser and reads the configuration file.
        Return Type : None
        Parameters : None
        '''
        self.config = ConfigParser()
        try:
            # Attempt to read the configuration file
            self.config.read("/home/coder/project/workspace/Project/config/config.properties")
        except Exception as e:
            # Log or print error if file reading fails
            raise Exception("Error"+str(e))

    def get_data(self, section, key):
        '''
        Method Name : get_data
        Author Name : Vivek Kasala
        Description : Retrieves the value for a given key from a specified section in the config file.
        Return Type : str (value from config)
        Parameters : section (str), key (str)
        '''
        try:
            # Try to fetch the value from the config file
            return self.config[section][key]
        
        except Exception as e:
            # Handle any other unexpected errors
            raise Exception("Error"+str(e))