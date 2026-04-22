"""Utility functions for cli module."""

import os

import junit_xml
import tabulate
from junit_xml import TestSuite, TestCase

from drheader import utils


def get_rules(rules_file=None, rules_uri=None, merge_default=False):
    pass


def tabulate_report(report):
    pass


def file_junit_report(rules, report):
    """Generates a JUnit XML report from a scan result.

    Args:
        rules (dict): The rules used to perform the scan.
        report (list): The report generated from the scan.
    """
    pass
