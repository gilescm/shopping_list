"""Generate command for creating shopping lists."""

import click

from .. import generate_shopping_list
from .. import data


@click.command('generate')
@click.argument('list_filename', type=click.Path())
@click.pass_obj
def generate_cmd(obj, list_filename):
    """Generate a shopping list file with the given filename."""
    from .utils.sheet import open_spreadsheet

    token_filename, sheet_name = obj
    spreadsheet = open_spreadsheet(token_filename, sheet_name)
    data_obj = data.Data(spreadsheet)
    generate_shopping_list.generate_shopping_list(spreadsheet, data_obj, list_filename)

