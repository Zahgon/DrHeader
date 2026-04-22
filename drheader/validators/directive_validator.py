"""Validator module for directives."""
from drheader import utils
from drheader.report import ErrorType, ReportItem
from drheader.validators import base

_DELIMITER_TYPE = 'value_delimiter'


class DirectiveValidator(base.ValidatorBase):
    """Validator class for validating directives.

    Attributes:
        headers (CaseInsensitiveDict): The headers to analyse.
    """

    def __init__(self, headers):
        """Initialises a DirectiveValidator instance with headers."""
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


def _get_key_value_directive(directive_name, directives_list):
    pass
