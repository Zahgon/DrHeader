"""Validator module for cookies."""
from drheader import utils
from drheader.report import ErrorType, ReportItem
from drheader.validators import base

_DELIMITER_TYPE = 'item_delimiter'


class CookieValidator(base.ValidatorBase):
    """Validator class for validating cookies.

    Attributes:
        cookies (CaseInsensitiveDict): The cookies to analyse.
    """

    def __init__(self, cookies):
        """Initialises a CookieValidator instance with cookies."""
        self.cookies = cookies

    def exists(self, config, header, **kwargs):
        """See base class."""
        pass

    def not_exists(self, config, header, **kwargs):
        """See base class."""
        pass

    def value(self, config, header, **kwargs):
        """Method not supported.

        Raises:
            UnsupportedValidationError: If the method is called.
        """
        raise base.UnsupportedValidationError("'Value' validations are not supported for cookies")

    def value_any_of(self, config, header, **kwargs):
        """Method not supported.

        Raises:
            UnsupportedValidationError: If the method is called.
        """
        raise base.UnsupportedValidationError("'Value-Any-Of' validations are not supported for cookies")

    def value_one_of(self, config, header, **kwargs):
        """Method not supported.

        Raises:
            UnsupportedValidationError: If the method is called.
        """
        raise base.UnsupportedValidationError("'Value-One-Of' validations are not supported for cookies")

    def must_avoid(self, config, header, **kwargs):
        """See base class."""
        pass

    def must_contain(self, config, header, **kwargs):
        """See base class."""
        pass

    def must_contain_one(self, config, header, **kwargs):
        """See base class."""
        pass
