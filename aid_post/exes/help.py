""" "aid-post help" command executable."""

# Copyright 2022-2026 Yucheng Liu. Under the AGPL 3.0 License.
# AGPL 3.0 License: https://www.gnu.org/licenses/agpl-3.0.txt .

import copy
import pydoc
import sys

# Aliases

_argv = sys.argv
_deepcopy = copy.deepcopy
_exit = sys.exit
_pager = pydoc.pager
_stderr = sys.stderr

# -

brief_usage = "aid-post help"
"""Brief usage."""

usage = str(f"Usage: {brief_usage}\nHelp: aid-post help")
"""Usage."""

# Nominal info strings

info = r"""

Usage: aid-post <command> ...
==== Commands ====
help:
    When:   You need help info. For example, now.
    How-to: aid-post help
info:
    When:   You need package info.
    How-to: aid-post info
create:
    When:   You create a new blend project with the defaults.
    How-to: aid-post create <path-to-project>
status:
    When:   You check the application status.
    How-to: aid-post status
project:
    When:   You select the blend project for the next session.
    How-to: aid-post project <path-to-project>
frags:
    When:   You select the folder of fragments for the next session.
    How-to: aid-post frags <path-to-frags>
start:
    When:   You start a session.
    How-to: aid-post start
    Notes:  You will be prompted with the command status. You need to confirm to continue.
reset:
    When:   You want to reset the app data.
    How-to: aid-post reset
    Notes:  You will lose the current app data after the reset.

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
        _pager(info)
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
