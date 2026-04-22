"""Main module and entry point for analysis."""
import json
import logging
import os

import requests
from requests.structures import CaseInsensitiveDict

from drheader import utils
from drheader.report import Reporter
from drheader.validators.cookie_validator import CookieValidator
from drheader.validators.directive_validator import DirectiveValidator
from drheader.validators.header_validator import HeaderValidator

_ALLOWED_HTTP_METHODS = ['delete', 'get', 'head', 'options', 'patch', 'post', 'put']
_CROSS_ORIGIN_HEADERS = ['cross-origin-embedder-policy', 'cross-origin-opener-policy']

with open(os.path.join(os.path.dirname(__file__), 'resources/delimiters.json')) as delimiters:
    _DELIMITERS = CaseInsensitiveDict(json.load(delimiters))


class Drheader:
    """Main class and entry point for analysis.

    Attributes:
        headers (CaseInsensitiveDict): The headers to analyse.
        cookies (CaseInsensitiveDict): The cookies to analyse.
        reporter (Reporter): Reporter instance that generates and holds the final report.
    """

    def __init__(self, headers=None, url=None, **kwargs):
        """Initialises a Drheader instance.

        At least one of <headers> and <url> must be defined. The value passed in <headers> is treated differently
        depending on whether a URL is provided. If a URL is provided, the headers passed are treated as request headers
        and are sent with the HTTP request to <url>. Otherwise, they are the raw headers that are analysed.

        Args:
            headers (dict): Either headers to analyse or a dict of headers to send with the request to <url>.
            url (str): URL from which to retrieve the headers to analyse.

        Raises:
            ValueError: If neither headers nor url is provided, or if url is not a valid URL.
        """
        if not url:
            if not headers:
                raise ValueError("Nothing provided for analysis. Either 'headers' or 'url' must be defined")
            else:
                headers_to_analyse = json.loads(headers) if isinstance(headers, str) else headers
        else:
            headers_to_analyse = _get_headers_from_url(url, headers=headers, **kwargs)

        self.cookies = CaseInsensitiveDict()
        self.headers = CaseInsensitiveDict(headers_to_analyse)
        self.reporter = Reporter()

        for cookie in self.headers.get('set-cookie', []):
            cookie = cookie.split('=', 1)
            self.cookies[cookie[0]] = cookie[1]

    def analyze(self, rules=None, cross_origin_isolated=False):
        """Analyses headers against a drHEADer ruleset.

        Args:
            rules (dict): (optional) The rules against which to assess the headers. Default rules are used if undefined.
            cross_origin_isolated (bool): (optional) A flag to enable cross-origin isolation rules. Default is False.

        Returns:
            A list containing all the rule violations found during analysis. The report consists of individual dict
            items per header and rule. Each item in the report will detail the non-compliant header, the rule violated
            and its associated severity, and, if applicable, the observed value of the header, any expected, disallowed
            or anomalous values, and the correct delimiter. For example:
            {
                'rule': 'Referrer-Policy',
                'message': 'Value does not match security policy. Exactly one of the expected items was expected',
                'severity': 'high',
                'value': 'origin-when-cross-origin'
                'expected': ['same-origin', 'strict-origin-when-cross-origin']
            }
        """
        pass

    def _validate_rules(self, config, validator, header, **kwargs):
        """Validates rules for a single header, directive or cookie."""
        pass

    def _validate_value_rules(self, config, validator, header, **kwargs):
        """Validates rules for a single header, directive or cookie."""
        pass

    def _add_to_report(self, report_item):
        """Adds a finding or list of findings to the final report."""
        pass


def _get_headers_from_url(url, method='head', **kwargs):
    """Retrieves headers from a URL."""
    pass


def _translate_to_case_insensitive_dict(dict_to_translate):
    """Recursively transforms a dict into a case-insensitive dict."""
    pass
