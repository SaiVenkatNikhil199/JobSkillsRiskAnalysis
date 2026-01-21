import os
from datetime import datetime
class Screenshot():
    @staticmethod
    def take_screenshot(driver,filename):
        '''
        Method Name : take_screenshot
        Author Name : Vivek Kasala
        Description : Takes a screenshot.
        Return Type : None
        Parameters : driver,filename
        '''
        try:
            folder="screenshot"
            if not os.path.exists(folder):
                os.makedirs(folder)
            timestamp=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_path=os.path.join(folder,f"{filename}_{timestamp}.png")
            driver.save_screenshot(file_path)
        except Exception as e:raise Exception("Error"+str(e))
            
            