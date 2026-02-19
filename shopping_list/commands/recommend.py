"""Recommend command for suggesting recipes."""

import click

from .. import recommend_recipe
from .. import data


@click.command('recommend')
@click.pass_obj
def recommend_cmd(obj):
    """Recommend recipes based on available ingredients."""
    from .utils.sheet import open_spreadsheet

    token_filename, sheet_name = obj
    spreadsheet = open_spreadsheet(token_filename, sheet_name)
    data_obj = data.Data(spreadsheet)
    recommend_recipe.recommend_recipe(spreadsheet, data_obj)

