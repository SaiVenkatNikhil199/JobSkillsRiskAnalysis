import os
import datetime
import subprocess
import shutil
import smtplib
from email.mime.base import MIMEBase
from email import encoders
from email.message import EmailMessage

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
            self.send_repot_to_email(folder)
        except Exception as e:
            print(f"Compression error: {e}")

    def generate_report(self):
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        timestamped_folder = f"{self.report_directory}_{timestamp}"
        allure_command = f"allure generate {self.report_directory} -o {timestamped_folder}"
        os.system(allure_command)
        self.compress_to_zip()

    def send_repot_to_email(self, folder):
        filename = f"{folder}.zip"

        if not os.path.exists(filename):
            print(f"File not found: {filename}")
            return

        # --- Email Setup ---
        sender = "worldpower890@gmail.com"
        password = "MasalaDosa@30"  # use app password if Gmail
        receiver = "worldpower890@gmail.com"

        msg = EmailMessage()
        msg["Subject"] = "Allure Test Report"
        msg["From"] = sender
        msg["To"] = receiver
        msg.set_content("Attached is the latest Allure test report.")

        # --- Attach the ZIP file ---
        with open(filename, "rb") as file:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(file.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(filename)}")
        msg.attach(part)

        # --- Send the email via SMTP ---
        try:
            # with smtplib.SMTP("smtp.gmail.com", 465) as server:  # Gmail’s SMTP and port
            #     server.starttls()
            #     server.login(sender, password)
            #     server.send_message(msg)
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(sender, password)
                server.send_message(msg)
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
