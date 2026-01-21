import os
import logging
from datetime import datetime

from _pytest import config
from utilities.config_reader import ConfigReader
def configure_logger():
    ''' Method Name : configure_logger 
    Author Name : Vivek Kasala 
    Description : Configures a logger instance with file handling and formatting. Creates a log file with a timestamp in the specified directory. 
    Return Type : logging.Logger Parameters : None '''
    configure=ConfigReader()
    try:
        logger=logging.getLogger()
        logger.setLevel(logging.INFO)
        log_dir=configure.get_data("Log_file","log_path")
        
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        timestamp=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        
        path=os.path.join(log_dir,f"log_{timestamp}.log")
        file=logging.FileHandler(path,mode='a')
        
        formatter=logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file.setFormatter(formatter)
        logger.addHandler(file)
        return logger
    except Exception as e:
        raise Exception("Error"+str(e))
        
