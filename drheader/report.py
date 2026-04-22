"""Primary module for report generation and storage."""
from enum import Enum
from typing import NamedTuple


class Reporter:
    """Class to generate and store reports from a scan.

    Attributes:
        report (list): The report detailing validation failures encountered during a scan.
    """

    def __init__(self):
        """Initialises a Reporter instance with an empty report."""
        self.report = []

    def add_item(self, item):
        """Adds a validation failure to the report.

        Args:
            item (ReportItem): The validation failure to be added.
        """
        pass


class ErrorType(Enum):
    AVOID = 'Must-Avoid directive included'
    CONTAIN = 'Must-Contain directive missed'
    CONTAIN_ONE = 'Must-Contain-One directive missed. At least one of the expected items was expected'
    DISALLOWED = '{} should not be returned'
    REQUIRED = '{} not included in response'
    VALUE = 'Value does not match security policy'
    VALUE_ANY = 'Value does not match security policy. At least one of the expected items was expected'
    VALUE_ONE = 'Value does not match security policy. Exactly one of the expected items was expected'


class ReportItem(NamedTuple):
    severity: str
    error_type: ErrorType
    header: str
    directive: str = None
    cookie: str = None
    value: str = None
    avoid: list = None
    expected: list = None
    anomalies: list = None
    delimiter: str = None
