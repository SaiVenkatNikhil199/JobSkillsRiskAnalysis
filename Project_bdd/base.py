import subprocess

def run_behave_tests():
    command = [
        "python3",
        "-m",
        "behave",
        "-f",
        "allure_behave.formatter:AllureFormatter",
        "-o",
        "/home/coder/project/workspace/Project/Report/report",
        "/home/coder/project/workspace/Project/features"
    ]
    subprocess.run(command, check=True)

if __name__ == "__main__":
    run_behave_tests()
