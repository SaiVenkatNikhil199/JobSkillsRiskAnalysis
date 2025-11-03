import os
import datetime
import subprocess
import shutil
import yagmail
# from dotenv import load_dotenv
import configparser


class AllureReporter:
    def __init__(self, report_directory, behave_features_directory):
        self.report_directory = report_directory
        self.behave_features_directory = behave_features_directory

    def run_behave_tests(self):
        command = f"python -m behave -f allure_behave.formatter:AllureFormatter -o {self.report_directory} {self.behave_features_directory}"
        subprocess.run(command, shell=True, check=True)

    def compress_to_zip(self, folder="Project/NewReport"):
        src_path = "Project/Report"
        try:
            shutil.make_archive(folder, "zip", src_path)
            print(f"Created ZIP: {folder}.zip")
            self.send_report_to_email(folder)
        except Exception as e:
            print(f"Compression error: {e}")

    def generate_report(self):
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        timestamped_folder = f"{self.report_directory}_{timestamp}"
        allure_command = f"allure generate {self.report_directory} -o {timestamped_folder}"
        os.system(allure_command)
        self.compress_to_zip()

    def send_report_to_email(self, folder):
        """Send the generated ZIP report using yagmail."""
        filename = f"{folder}.zip"

        if not os.path.exists(filename):
            print(f"❌ File not found: {filename}")
            return

        sender = "worldpower890@gmail.com"
        receiver = "worldpower890@gmail.com"
        subject = "Allure Test Report"
        body = "Attached is the latest Allure test report."


        # load_dotenv()
        config = configparser.ConfigParser()
        config.read('config/config.ini')
        # password_ = os.getenv('allure_report_sender_password')
        password_ = config.get('credentials','allure_report_sender_password')
        print(password_)
        try:
            print("Sending report via yagmail...")
            yag = yagmail.SMTP(user=sender,password=password_)  # will prompt OAuth on first use
            yag.send(
                to=receiver,
                subject=subject,
                contents=body,
                attachments=filename
            )
            print(f"Email sent successfully to {receiver}")
        except Exception as e:
            print(f"Failed to send email: {e}")


def run_tests_and_generate_report(report_directory, behave_features_directory):
    allure_reporter = AllureReporter(report_directory, behave_features_directory)
    allure_reporter.run_behave_tests()
    allure_reporter.generate_report()


if __name__ == "__main__":
    report_directory = "/home/coder/project/workspace/Project/Report/AllureReports"
    behave_features_directory = "/home/coder/project/workspace/Project/features"
    run_tests_and_generate_report(report_directory, behave_features_directory)
