# -*- coding: utf-8 -*-
"""Utility functions for core module."""
import io
import os
from typing import NamedTuple

import requests
import yaml


class KeyValueDirective(NamedTuple):
    key: str
    value: list
    raw_value: str = None


def default_rules():
    """Returns the drHEADer default ruleset."""
    pass


def load_rules(rules_file=None, rules_uri=None, merge_default=False):
    """Returns a drHEADer ruleset from a file.

    The loaded ruleset can be configured to be merged with the default drHEADer rules. If a rule exists in both the
    custom rules and default rules, the custom one will take priority and override the default one. Otherwise, the new
    custom rule will be appended to the default rules. If no file is provided, the default rules will be returned.

    Args:
        rules_file (file): (optional) The YAML file containing the ruleset.
        rules_uri (str): (optional) The YAML file containing the ruleset.
        merge_default (bool): (optional) Merge the custom ruleset with the drHEADer default ruleset. Default is False.

    Returns:
        A dict containing the loaded rules.
    """
    pass


def parse_policy(policy, item_delimiter=None, key_value_delimiter=None, value_delimiter=None, strip_chars=None, keys_only=False):  # noqa: E501
    """Parses a policy string into a list of individual directives.

    Args:
        policy (str): The policy to be parsed.
        item_delimiter (str): (optional) The character that delimits individual directives.
        key_value_delimiter (str): (optional) The character that delimits keys and values in key-value directives.
        value_delimiter (str): (optional) The character that delimits individual values in key-value directives.
        strip_chars (str): (optional) A string of characters to strip from directive values.
        keys_only (bool): (optional) A flag to return only keys from key-value directives. Default is False.

    Returns:
        A list of directives.
    """
    pass


def get_rules_from_uri(uri):
    pass


def _merge_with_default_rules(rules):
    pass


def _extract_key_value_directive(directive, value_delimiter, strip_chars):
    pass
