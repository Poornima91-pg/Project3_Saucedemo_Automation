import json
import csv
import allure
import logging

# Create module-level logger
logger = logging.getLogger(__name__)

@allure.step("Read valid users from JSON: {json_path}")
def read_valid_users(json_path):
    """
    Read and return the list of valid users from the given JSON file.
    """
    logger.info(f"Reading valid users from: {json_path}")
    with open(json_path) as f:
        data = json.load(f)
        return data["valid_users"]

@allure.step("Read invalid users from JSON: {json_path}")
def read_invalid_users(json_path):
    """
        Read and return the list of invalid users from the given JSON file.
        """
    logger.info(f"Reading invalid users from: {json_path}")
    with open(json_path) as f:
        data = json.load(f)
        return data["invalid_users"]

@allure.step("Reading keyword-driven CSV file: {csv_file_path}")
def read_csv(csv_file_path):
    """
    Each row in the CSV must contain the following columns:
        - Testcase: Name/ID of the test case
        - Steps: Description of the step
        - Keyword: Command/keyword to execute
        - Value: Input value for the keyword (optional)
        """
    steps = []

    with open(csv_file_path, mode='r') as file:
        reader = csv.DictReader(file)

        for row in reader:

            steps.append({
                "Testcase": row["Testcase"],
                "Steps": row["Steps"],
                "Keyword": row["Keyword"],
                "Value": row["Value"]
            })
    return steps





