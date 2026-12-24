""" "aid-post" command executable."""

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

brief_usage = "aid-post <command> ..."
"""Brief usage."""

usage = str(f"Usage: {brief_usage}\nHelp: aid-post help")
"""Usage."""

# Nominal info strings

info = str(f"AIDesign-Post-Modeling (aid-post) {pack_info.ver}\n{usage}")
"""Primary info to display."""

# -
# Error info strings

unknown_cmd_info = str(f'"{brief_usage}" gets an unknown command: {{}}\n{usage}')
"""Info to display when the executable gets an unknown command."""

unknown_arg_info = str(f'"{brief_usage}" gets an unknown argument: {{}}\n{usage}')
"""Info to display when the executable gets an unknown argument."""

# -

argv_copy = None
"""Consumable copy of sys.argv."""


def _run_command():
    """Run the command."""
    global argv_copy

    argv_copy = [str(elem) for elem in argv_copy]
    assert len(argv_copy) > 0
    command = argv_copy.pop(0)
    command = str(command)

    if len(command) <= 0:
        print(unknown_cmd_info.format(command), file=_stderr)
        _exit(1)
    elif command[0] == "-":
        print(unknown_arg_info.format(command), file=_stderr)
        _exit(1)
    elif command == "create":
        from aid_post.exes import aid_post_create

        aid_post_create.argv_copy = argv_copy
        aid_post_create.run()
    elif command == "status":
        from aid_post.exes import aid_post_status

        aid_post_status.argv_copy = argv_copy
        aid_post_status.run()
    elif command == "help":
        from aid_post.exes import aid_post_help

        aid_post_help.argv_copy = argv_copy
        aid_post_help.run()
    elif command == "project":
        from aid_post.exes import aid_post_project

        aid_post_project.argv_copy = argv_copy
        aid_post_project.run()
    elif command == "frags":
        from aid_post.exes import aid_post_frags

        aid_post_frags.argv_copy = argv_copy
        aid_post_frags.run()
    elif command == "reset":
        from aid_post.exes import aid_post_reset

        aid_post_reset.argv_copy = argv_copy
        aid_post_reset.run()
    elif command == "start":
        from aid_post.exes import aid_post_start

        aid_post_start.argv_copy = argv_copy
        aid_post_start.run()
    elif command == "info":
        from aid_post.exes import aid_post_info

        aid_post_info.argv_copy = argv_copy
        aid_post_info.run()
    else:  # elif command is AnyOther:
        print(unknown_cmd_info.format(command), file=_stderr)
        _exit(1)
    # end if


def main():
    """Starts the executable."""
    global argv_copy
    argv_length = len(_argv)

    assert argv_length >= 1

    if argv_length == 1:
        print(info)
        _exit(0)
    else:  # elif argv_length > 1:
        argv_copy = _deepcopy(_argv)
        argv_copy.pop(0)
        _run_command()


if __name__ == "__main__":
    main()
