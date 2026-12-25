""" "aid-post info" command executable."""

# Copyright 2022-2026 Yucheng Liu. Under the AGPL 3.0 License.
# AGPL 3.0 License: https://www.gnu.org/licenses/agpl-3.0.txt .

import copy
import sys

from aid_post.libs import pack_info

# Aliases

_argv = sys.argv
_deepcopy = copy.deepcopy
_exit = sys.exit
_stderr = sys.stderr

# -

brief_usage = "aid-post info"
"""Brief usage."""

usage = str(f"Usage: {brief_usage}\nHelp: aid-post help")
"""Usage."""

# Nominal info strings

info = rf"""

AIDesign-Post-Modeling package info:
    Package name:   {pack_info.pack_name}
    Version:        {pack_info.ver}
    Author:         {pack_info.author}
    Copyright:      {pack_info.cr}
    Description:    {pack_info.desc}

""".strip()
"""Primary info to display."""

# End of nominal info strings
# Error info strings

too_many_args_info = str(f'"{brief_usage}" gets too many arguments\nExpects 0 arguments; Gets {{}} arguments\n{usage}')
"""Info to display when getting too many arguments."""

# -

argv_copy = None
"""Consumable copy of sys.argv."""


def run():
    """Runs the executable as a command."""
    global argv_copy
    argv_copy_length = len(argv_copy)

    assert argv_copy_length >= 0

    if argv_copy_length == 0:
        print(info)
        _exit(0)
    else:  # elif argv_copy_length > 0:
        print(too_many_args_info.format(argv_copy_length), file=_stderr)
        _exit(1)


def main():
    """Starts the executable."""
    global argv_copy
    argv_length = len(_argv)

    assert argv_length >= 1

    argv_copy = _deepcopy(_argv)
    argv_copy.pop(0)
    run()


if __name__ == "__main__":
    main()
