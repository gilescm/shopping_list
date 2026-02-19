
import click
import glob
import os


class GlobPath(click.Path):
    """
    Custom Click path type that supports glob patterns.
    Expands globs and returns the first matching file.
    """
    def convert(self, value, param, ctx):
        # Expand user home directory and environment variables
        expanded_value = os.path.expanduser(os.path.expandvars(value))
        
        # Check if it's a glob pattern
        if '*' in expanded_value or '?' in expanded_value:
            filenames_list = glob.glob(expanded_value, recursive=True)
            if len(filenames_list) == 0:
                self.fail(f"The file glob {value} did not match any files.", param, ctx)
            # Return the first match
            value = filenames_list[0]
        else:
            value = expanded_value
        
        # Use parent class validation for the resolved path
        return super().convert(value, param, ctx)