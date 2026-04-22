"""Console script for drheader."""
import ast
import json
import logging
import os
import sys
from json import JSONDecodeError

import click
import jsonschema
from click import Choice, File, ParamType

from drheader import Drheader
from drheader.cli import utils

_OUTPUT_TYPES = ['json', 'table']


class URLParamType(ParamType):

    name = 'URL'

    def convert(self, value, param, ctx):
        pass


@click.group(context_settings={'show_default': True})
@click.version_option()
def main():
    """Console script for drheader."""


@main.group()
def compare():
    """Compare headers with drheader."""


@main.group()
def scan():
    """Scan endpoints with drheader."""


@compare.command(context_settings={
    'default_map': {
        'output': 'table'
    }
})
@click.argument('file', type=File(), required=True)
@click.option('--cross-origin-isolated', '-co', is_flag=True, help='Enable cross-origin isolation validations')
@click.option('--debug', '-d', is_flag=True, help='Enable debug logging')
@click.option('--junit', '-j', is_flag=True, help='Generate a JUnit report')
@click.option('--merge', '-m', is_flag=True, help='Merge a custom ruleset with the default rules')
@click.option('--output', '-o', type=Choice(_OUTPUT_TYPES, case_sensitive=False), help='Report output format')
@click.option('--rules-file', '-rf', type=File(), help='Use a custom ruleset, loaded from file')
@click.option('--rules-uri', '-ru', metavar='URI', help='Use a custom ruleset, downloaded from URI')
def single(file, cross_origin_isolated, debug, junit, merge, output, rules_file, rules_uri):
    pass


@compare.command(context_settings={
    'default_map': {
        'output': 'table'
    }
})
@click.argument('file', type=File(), required=True)
@click.option('--cross-origin-isolated', '-co', is_flag=True, help='Enable cross-origin isolation validations')
@click.option('--debug', '-d', is_flag=True, help='Enable debug logging')
@click.option('--merge', '-m', is_flag=True, help='Merge a custom ruleset with the default rules')
@click.option('--output', '-o', type=Choice(_OUTPUT_TYPES, case_sensitive=False), help='Report output format')
@click.option('--rules-file', '-rf', type=File(), help='Use a custom ruleset, loaded from file')
@click.option('--rules-uri', '-ru', metavar='URI', help='Use a custom ruleset, downloaded from URI')
def bulk(file, cross_origin_isolated, debug, merge, output, rules_file, rules_uri):
    pass


@scan.command(context_settings={
    'default_map': {
        'output': 'table'
    },
    'ignore_unknown_options': True
})
@click.argument('target_url', type=URLParamType(), required=True)
@click.argument('request_args', type=click.UNPROCESSED, nargs=-1)
@click.option('--cross-origin-isolated', '-co', is_flag=True, help='Enable cross-origin isolation validations')
@click.option('--debug', '-d', is_flag=True, help='Enable debug logging')
@click.option('--junit', '-j', is_flag=True, help='Generate a JUnit report')
@click.option('--merge', '-m', is_flag=True, help='Merge a custom ruleset with the default rules')
@click.option('--output', '-o', type=Choice(_OUTPUT_TYPES, case_sensitive=False), help='Report output format')
@click.option('--rules-file', '-rf', type=File(), help='Use a custom ruleset, loaded from file')
@click.option('--rules-uri', '-ru', metavar='URI', help='Use a custom ruleset, downloaded from URI')
def single(target_url, request_args, cross_origin_isolated, debug, junit, merge, output, rules_file, rules_uri):  # noqa: E501, F811
    pass


@scan.command(context_settings={
    'default_map': {
        'file_format': 'json',
        'output': 'table'
    }
})
@click.argument('file', type=File(), required=True)
@click.option('--cross-origin-isolated', '-co', is_flag=True, help='Enable cross-origin isolation validations')
@click.option('--debug', '-d', is_flag=True, help='Enable debug logging')
@click.option('--file-format', '-ff', type=Choice(['json', 'txt'], case_sensitive=False), help='FILE input format')
@click.option('--merge', '-m', is_flag=True, help='Merge a custom ruleset with the default rules')
@click.option('--output', '-o', type=Choice(_OUTPUT_TYPES, case_sensitive=False), help='Report output format')
@click.option('--rules-file', '-rf', type=File(), help='Use a custom ruleset, loaded from file')
@click.option('--rules-uri', '-ru', metavar='URI', help='Use a custom ruleset, downloaded from URI')
def bulk(file, cross_origin_isolated, debug, file_format, merge, output, rules_file, rules_uri):  # noqa: F811
    pass


def start():
    try:
        main()
    except Exception as e:
        click.secho(str(e), fg='red')


if __name__ == '__main__':
    start()
