#!/usr/bin/env python

"""CLI interface for shopping_list."""

import glob
import os
import click


from . import version
from .commands.generate import generate_cmd
from .commands.recommend import recommend_cmd
from .commands.utils.sheet import GlobPath

# This creates a subcommand "group" to allow all subcommands to share the same options via the "context"
# See https://click.palletsprojects.com/en/stable/commands-and-groups/#groups
@click.group() 
@click.option(
    '-t', '--token-filename',
    'token_filename',
    type=GlobPath(exists=True, dir_okay=False, resolve_path=True),
    required=True,
    help='Path to the OAuth token file (supports glob patterns)'
)
@click.option(
    '-s', '--sheet-name',
    'sheet_name',
    required=True,
    help='Name of the Google Sheet'
)
@click.version_option(version=version.version_string, prog_name='shopping_list')
@click.pass_context
def cli(ctx, token_filename, sheet_name):
    """A tool for generating shopping lists from a Google Sheet."""
    ctx.obj = (token_filename, sheet_name)


# Register commands for the group
cli.add_command(generate_cmd)
cli.add_command(recommend_cmd)


def main():
    """Entry point for the CLI."""
    cli()

