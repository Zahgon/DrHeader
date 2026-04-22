"""Validator module for headers."""
from drheader import utils
from drheader.report import ErrorType, ReportItem
from drheader.validators import base

_DELIMITER_TYPE = 'item_delimiter'
_POLICY_HEADERS = ['content-security-policy', 'feature-policy', 'permissions-policy']
_STRIP_HEADERS = ['clear-site-data']


class HeaderValidator(base.ValidatorBase):
    """Validator class for validating headers.

    Attributes:
        headers (CaseInsensitiveDict): The headers to analyse.
    """

    def __init__(self, headers):
        """Initialises a HeaderValidator instance with headers."""
        self.headers = headers

    def exists(self, config, header, **kwargs):
        """See base class."""
        pass

    def not_exists(self, config, header, **kwargs):
        """See base class."""
        pass

    def value(self, config, header, **kwargs):
        """See base class."""
        pass

    def value_any_of(self, config, header, **kwargs):
        """See base class."""
        pass

    def value_one_of(self, config, header, **kwargs):
        """See base class."""
        pass

    def must_avoid(self, config, header, **kwargs):
        """See base class."""
        pass

    def must_contain(self, config, header, **kwargs):
        """See base class."""
        pass

    def must_contain_one(self, config, header, **kwargs):
        """See base class."""
        pass

    def _validate_must_avoid_for_policy_header(self, config, header):
        pass
