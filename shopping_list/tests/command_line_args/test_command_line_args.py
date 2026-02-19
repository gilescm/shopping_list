import unittest
import os
from click.testing import CliRunner
from shopping_list import version

from shopping_list.cli import cli

test_list_filename = 'test_list.txt'
test_token_filename = 'test_token.json'
test_sheet_name = 'Google Sheet Title'

token_path = os.path.join(os.path.dirname(__file__), test_token_filename)


class TestCommandLineArgs(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures."""
        self.runner = CliRunner()

    def test_valid_recommend(self):
        '''
        Test a valid set of arguments for the recipe recommendation behaviour.
        '''
        result = self.runner.invoke(
            cli,
            ['-t', token_path, '-s', test_sheet_name, 'recommend']
        )

        # Will fail due to invalid token file, but should parse args correctly
        # The error should be from Google auth, not from Click argument parsing
        self.assertNotEqual(result.exit_code, 0)
        self.assertNotIn('Missing option', result.output)

    def test_valid_generate(self):
        '''
        Test a valid set of arguments for the list generation behaviour.
        '''
        result = self.runner.invoke(
            cli,
            ['-t', token_path, '-s', test_sheet_name, 'generate', test_list_filename]
        )

        # Will fail due to invalid token file, but should parse args correctly
        # The error should be from Google auth, not from Click argument parsing
        self.assertNotEqual(result.exit_code, 0)
        self.assertNotIn('Missing option', result.output)

    def test_missing_token_filename(self):
        '''
        Test that missing token filename is caught.
        '''
        result = self.runner.invoke(
            cli,
            ['-s', test_sheet_name, 'generate', test_list_filename]
        )

        # Should fail with non-zero exit code
        self.assertNotEqual(result.exit_code, 0)
        self.assertIn('token-filename', result.output)

    def test_missing_sheet_name(self):
        '''
        Test that missing sheet name is caught.
        '''
        result = self.runner.invoke(
            cli,
            ['-t', token_path, 'generate', test_list_filename]
        )

        # Should fail with non-zero exit code
        self.assertNotEqual(result.exit_code, 0)
        self.assertIn('sheet-name', result.output)

    def test_no_subcommand_shows_help(self):
        '''
        Test that running without a subcommand shows help.
        '''
        result = self.runner.invoke(
            cli,
            []
        )

        self.assertNotEqual(result.exit_code, 0)
        self.assertIn('[OPTIONS] COMMAND [ARGS]...', result.output)
        self.assertIn('A tool for generating shopping lists from a Google Sheet.', result.output)
        self.assertIn('--help', result.output)
        self.assertIn('Show this message and exit.', result.output)

    def test_version_option(self):
        '''
        Test that --version option works.
        '''
        result = self.runner.invoke(
            cli,
            ['--version']
        )

        # Should exit successfully and show version
        self.assertEqual(result.exit_code, 0)
        self.assertIn(version.version_string, result.output)
