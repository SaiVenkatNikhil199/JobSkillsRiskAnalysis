# from email.mime import message
import os
import datetime
import subprocess

# converitng to zip
import os 
import shutil

# sending the report to email

from email.mime.base import MIMEBase
from email import encoders


class AllureReporter:
    def __init__(self, report_directory, behave_features_directory):
        self.report_directory = report_directory
        self.behave_features_directory = behave_features_directory

    def run_behave_tests(self):
        command = f"python -m behave -f allure_behave.formatter:AllureFormatter -o {self.report_directory} {self.behave_features_directory}"
        subprocess.run(command, shell=True, check=True)

    def compress_to_zip(self,folder='NewReport'):
        src_path = "Project/Report"
        output_path = f"Project/{folder}"
        try:
            shutil.make_archive(output_path,"zip",src_path)
        except Exception as e:
            print(e)

    def generate_report(self):
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        timestamped_folder = f"{self.report_directory}_{timestamp}"
        allure_command = f"allure generate {self.report_directory} -o {timestamped_folder}"
        os.system(allure_command)

        self.compress_to_zip()
    
    def send_repot_to_email(self,folder):
        filename = f"{folder}.zip"

        with open(filename,'rb') as file:
            part = MIMEBase('application','octet-stream')
            part.set_payload(file.read())

        encoders.encode_base64(part)

        part.add_header(
            "Content-Disposition",
            f"attachment; filename= {filename}",
        )

        



def run_tests_and_generate_report(report_directory, behave_features_directory):
    allure_reporter = AllureReporter(report_directory, behave_features_directory)
    allure_reporter.run_behave_tests()
    allure_reporter.generate_report()

    


if __name__ == "__main__":
    report_directory = "/home/coder/project/workspace/Project/Report/AllureReports"
    behave_features_directory = "/home/coder/project/workspace/Project/features"
    run_tests_and_generate_report(report_directory, behave_features_directory)
