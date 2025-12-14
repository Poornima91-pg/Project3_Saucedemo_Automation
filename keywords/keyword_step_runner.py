import logging

# Create a logger for this module
logger = logging.getLogger(__name__)

class StepRunner:
    """
    Responsible for executing each step from the test data.
    Handles:
    - Placeholder replacement
    - Logging
    - Keyword method invocation
    """
    def run_steps(self, keyword_obj, steps, user):
        """
        Runs each step defined in the steps list.

        :param keyword_obj: Object containing all keyword functions (KeywordManager)
        :param steps: List of dicts from CSV/Excel/JSON representing each step
        :param user: User data dict for placeholder replacements
         """
        for step in steps:
            # Extract step details
            step_no = step["Steps"]
            kw = step["Keyword"]
            value = step["Value"]

            # Placeholder replacements for username & password
            if value:
                value = value.replace("{username}", user["username"])
                value = value.replace("{password}", user["password"])
                value = value.replace("{expected}", user["expected"])

            # Log step execution
            logger.info(f"Step {step_no}: Executing keyword '{kw}' with value '{value}'")

            # Fetch the keyword method dynamically
            # (The function name must match 'Keyword' column)
            keyword_method = getattr(keyword_obj, kw)

            # Execute the keyword action
            keyword_method(value)


