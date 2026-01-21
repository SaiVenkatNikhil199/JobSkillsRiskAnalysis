import os
from datetime import datetime
from time import sleep
from utilities.config_reader import ConfigReader
class AllureReporter:
    config=ConfigReader()
    BASE_DIRECTORY=config.get_data("Base_report","report_path")
    RESULTS_DIRECTORY = os.path.join(BASE_DIRECTORY,"Allure")
    REPORT_DIRECTORY = os.path.join(BASE_DIRECTORY,"AllureReports")
    def __init__(self):
        '''
        Method Name : __init__
        Author Name : Vivek Kasala
        Description : Creates necessary directories for storing Allure results and reports.
        Return Type : None
        Parameters : None
        '''
        try:
            sleep(2)
            os.makedirs(self.RESULTS_DIRECTORY,exist_ok=True)
            os.makedirs(self.REPORT_DIRECTORY,exist_ok=True)
        except Exception as e:
            raise Exception("Error"+str(e))
    def generate_report(self):
        
        ''' Method Name : generate_report Author 
        Name : Vivek Kasala 
        Description : Generates an Allure report by executing the allure command. 
        Return Type : None Parameters : None '''
        try:
            sleep(2)
            timestamp=datetime.now().strftime("%Y%m%d%H%M%S")
            timestamped_folder=os.path.join(self.REPORT_DIRECTORY,f"AllureReports_{timestamp}")
            allure_command=f"allure generate {self.RESULTS_DIRECTORY} -o {timestamped_folder}"
            os.system(allure_command)
        except Exception as e:
            raise Exception("Error"+str(e))
