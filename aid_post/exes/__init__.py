""" "aid-post" command executable."""

# Copyright 2022-2026 Yucheng Liu. Under the AGPL 3.0 License.
# AGPL 3.0 License: https://www.gnu.org/licenses/agpl-3.0.txt .

import copy
import importlib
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
        create_command = importlib.import_module("aid_post.exes.create")
        create_command.argv_copy = argv_copy
        create_command.run()
    elif command == "status":
        status_command = importlib.import_module("aid_post.exes.status")
        status_command.argv_copy = argv_copy
        status_command.run()
    elif command == "help":
        help_command = importlib.import_module("aid_post.exes.help")
        help_command.argv_copy = argv_copy
        help_command.run()
    elif command == "project":
        project_command = importlib.import_module("aid_post.exes.project")
        project_command.argv_copy = argv_copy
        project_command.run()
    elif command == "frags":
        frags_command = importlib.import_module("aid_post.exes.frags")
        frags_command.argv_copy = argv_copy
        frags_command.run()
    elif command == "reset":
        reset_command = importlib.import_module("aid_post.exes.reset")
        reset_command.argv_copy = argv_copy
        reset_command.run()
    elif command == "start":
        start_command = importlib.import_module("aid_post.exes.start")
        start_command.argv_copy = argv_copy
        start_command.run()
    elif command == "info":
        info_command = importlib.import_module("aid_post.exes.info")
        info_command.argv_copy = argv_copy
        info_command.run()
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
