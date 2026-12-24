"""Executable that tests the app as a blackbox."""

# Copyright 2022-2026 Yucheng Liu. Under the AGPL 3.0 License.
# AGPL 3.0 License: https://www.gnu.org/licenses/agpl-3.0.txt .

import asyncio
import json
import os
import pathlib
import re
import shutil
import threading
import typing
import unittest
from os import path as ospath

_copytree = shutil.copytree
_create_subprocess_shell = asyncio.create_subprocess_shell
_dump = json.dump
_exists = ospath.exists
_IO = typing.IO
_isdir = ospath.isdir
_isfile = ospath.isfile
_join = ospath.join
_listdir = os.listdir
_load = json.load
_makedirs = os.makedirs
_Path = pathlib.Path
_PIPE = asyncio.subprocess.PIPE
_remove = os.remove
_re_compile = re.compile
_rmtree = shutil.rmtree
_run = asyncio.run
_TestCase = unittest.TestCase
_Thread = threading.Thread

_timeout = float(30)

_tests_path = str(_Path(__file__).parent)
_repo_path = str(_Path(_tests_path).parent.parent)
_test_data_path = _join(_repo_path, ".aid_post_test_data")

_default_configs_path = _join(_repo_path, "aid_post_default_configs")
_default_test_data_path = _join(_default_configs_path, "test_data")

_app_data_path = _join(_repo_path, ".aid_post_appdata")

_log_loc = _join(_test_data_path, "log.txt")
_proj_path = _join(_test_data_path, "test_project")
_frags_path = _join(_test_data_path, "test_frags")
_default_proj_path = _join(_default_test_data_path, "test_project")
_default_frags_path = _join(_default_test_data_path, "test_frags")
_start_status_loc = _join(_app_data_path, "blend_start_status.json")
_start_status_backup_loc = _join(_test_data_path, "blend_start_status_backup.json")


def _fix_newline_format(instr):
    """Fix the newline format."""
    instr = str(instr)

    result = instr
    result = result.replace("\r\n", "\n")
    result = result.replace("\r", "\n")
    return result


async def _async_run_cmd(cmd, instr=""):
    """Async the run command."""
    cmd = str(cmd)
    instr = str(instr)

    subproc = await _create_subprocess_shell(cmd=cmd, stdin=_PIPE, stdout=_PIPE, stderr=_PIPE)
    inbytes = instr.encode("utf-8", "replace")
    out, err = await subproc.communicate(inbytes)
    exit_code = await subproc.wait()

    out = out.decode("utf-8", "replace")
    out = _fix_newline_format(out)
    err = err.decode("utf-8", "replace")
    err = _fix_newline_format(err)
    result = exit_code, out, err
    return result


def _run_cmd(cmd, instr=""):
    """Run the command."""
    cmd = str(cmd)
    instr = str(instr)

    result = _run(_async_run_cmd(cmd, instr))
    return result


class _FuncThread(_Thread):
    """Represent a FuncThread class."""

    def __init__(self, group=None, target=None, name=None, args=(), kwargs={}, *, daemon=None):
        """Initialize the instance with the given arguments.

        Args:
            group: Group.
            target: Target.
            name: Name.
            args: Arguments
            kwargs: Keyword arguments.
            *: Positional-keyword and keyword-only arguments separator.
            daemon: Daemon thread switch.
        """
        super().__init__(group=group, target=target, name=name, args=args, kwargs=kwargs, daemon=daemon)
        self._target = target
        self._args = args
        self._kwargs = kwargs
        self._result = None

    def run(self):
        """Runs the thread."""
        # Adopted from CPython standard library threading source code
        # Ref: https://github.com/python/cpython/blob/main/Lib/threading.py
        try:
            if self._target is not None:
                self._result = self._target(*self._args, **self._kwargs)
        finally:
            # Avoid reference cycles
            del self._target
            del self._args
            del self._kwargs

    def join(self, timeout=None):
        """Joins the thread.

        Args:
            timeout: Timeout length in seconds.

        Returns:
            self._result: Result. Return value.
        """
        super().join(timeout=timeout)
        return self._result


def _load_json(from_loc):
    """Load the json."""
    from_loc = str(from_loc)

    file = open(from_loc, "r")
    result = _load(file)
    file.close()

    result = dict(result)
    return result


def _save_json(from_dict, to_loc):
    """Save the json."""
    from_dict = dict(from_dict)
    to_loc = str(to_loc)

    file = open(to_loc, "w+")
    _dump(from_dict, file, indent=4)
    file.close()


class _TestCmd(_TestCase):
    """Represent a TestCmd class."""

    def __init__(self, methodName=""):
        """Initialize the instance with the given arguments.

        Args:
            methodName: Method name.
        """
        super().__init__(methodName=methodName)
        self._log: _IO = None

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        _makedirs(_test_data_path, exist_ok=True)
        self._log = open(_log_loc, "a+")

        start_info = str("\n- Test case {}\n\n").format(type(self).__name__)
        self._log.write(start_info)

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        end_info = str("\n- End of test case {}\n\n").format(type(self).__name__)
        self._log.write(end_info)

        self._log.flush()
        self._log.close()

    def _logstr(self, str_to_log):
        """Logstr the operation."""
        str_to_log = str(str_to_log)

        if self._log is not None:
            self._log.write(str_to_log)

    def _log_method_start(self, method_name):
        """Log the method start."""
        method_name = str(method_name)

        info = "-- Test method {}\n".format(method_name)
        self._logstr(info)

    def _log_method_end(self, method_name):
        """Log the method end."""
        method_name = str(method_name)

        info = "-- End of test method {}\n".format(method_name)
        self._logstr(info)

    def _log_cmdout_start(self, cmd, stream_name):
        """Log the cmdout start."""
        cmd = str(cmd)
        stream_name = str(stream_name)

        info = '--- "{}" {}\n'.format(cmd, stream_name)
        self._logstr(info)

    def _log_cmdout_end(self, cmd, stream_name):
        """Log the cmdout end."""
        cmd = str(cmd)
        stream_name = str(stream_name)

        info = '--- End of "{}" {}\n'.format(cmd, stream_name)
        self._logstr(info)

    def _log_cmdout(self, cmd, stream_name, out):
        """Log the cmdout."""
        cmd = str(cmd)
        stream_name = str(stream_name)
        out = str(out)

        self._log_cmdout_start(cmd, stream_name)

        out_info = "{}\n".format(out)
        self._logstr(out_info)

        self._log_cmdout_end(cmd, stream_name)

    def _backup_app_data(self):
        """Back up the app data."""
        status = _load_json(_start_status_loc)
        _save_json(status, _start_status_backup_loc)

    def _restore_app_data(self):
        """Restore the app data."""
        status = _load_json(_start_status_backup_loc)
        _save_json(status, _start_status_loc)

        if _exists(_start_status_backup_loc):
            _remove(_start_status_backup_loc)


class _TestSimpleCmd(_TestCmd):
    """Represent a TestSimpleCmd class."""

    def _test_cmd_norm(self, cmd, instr=""):
        """Test the command normalize."""
        cmd = str(cmd)
        instr = str(instr)

        thread = _FuncThread(target=_run_cmd, args=[cmd, instr])
        thread.start()
        exit_code, out, err = thread.join(_timeout)
        timed_out = thread.is_alive()

        self._log_cmdout(cmd, "stdout", out)
        self._log_cmdout(cmd, "stderr", err)

        fail_msg = 'Running "{}" results in a timeout'.format(cmd)
        self.assertTrue(timed_out is False, fail_msg)

        fail_msg = 'Running "{}" results in an unexpected exit code: {}'.format(cmd, exit_code)
        self.assertTrue(exit_code == 0, fail_msg)


class TestBlend(_TestSimpleCmd):
    """Tests for the "aid-post" command."""

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        cmd = "aid-post"
        instr = ""
        self._log_method_start(method_name)
        self._test_cmd_norm(cmd, instr)
        self._log_method_end(method_name)


class TestBlendHelp(_TestSimpleCmd):
    """Tests for the "aid-post help" command."""

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        cmd = "aid-post help"
        instr = ""
        self._log_method_start(method_name)
        self._test_cmd_norm(cmd, instr)
        self._log_method_end(method_name)


class TestBlendStatus(_TestSimpleCmd):
    """Tests for the "aid-post status" command."""

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        cmd = "aid-post status"
        instr = ""
        self._log_method_start(method_name)
        self._test_cmd_norm(cmd, instr)
        self._log_method_end(method_name)


class TestBlendReset(_TestSimpleCmd):
    """Tests for the "aid-post reset" command."""

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        self._backup_app_data()

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        self._restore_app_data()

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        cmd = "aid-post reset"
        instr = ""
        self._log_method_start(method_name)
        self._test_cmd_norm(cmd, instr)
        self._log_method_end(method_name)


class TestBlendInfo(_TestSimpleCmd):
    """Tests for the "aid-post info" command."""

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        cmd = "aid-post info"
        instr = ""
        self._log_method_start(method_name)
        self._test_cmd_norm(cmd, instr)
        self._log_method_end(method_name)


class TestBlendCreate(_TestCmd):
    """Tests for the "aid-post create" command."""

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        _rmtree(_proj_path, ignore_errors=True)

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        _rmtree(_proj_path, ignore_errors=True)

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        self._log_method_start(method_name)

        cmd = "aid-post create {}".format(_proj_path)
        instr = ""
        thread = _FuncThread(target=_run_cmd, args=[cmd, instr])
        thread.start()
        exit_code, out, err = thread.join(_timeout)
        timed_out = thread.is_alive()

        self._log_cmdout(cmd, "stdout", out)
        self._log_cmdout(cmd, "stderr", err)

        fail_msg = 'Running "{}" results in a timeout'.format(cmd)
        self.assertTrue(timed_out is False, fail_msg)

        fail_msg = 'Running "{}" results in an unexpected exit code: {}'.format(cmd, exit_code)
        self.assertTrue(exit_code == 0, fail_msg)

        format_incorrect_info = "project format incorrect"

        isdir = _isdir(_proj_path)
        fail_msg = "{} is not a directory; {}".format(_proj_path, format_incorrect_info)
        self.assertTrue(isdir, fail_msg)

        model_fnames = ["blenders_config.json"]
        contents = _listdir(_proj_path)
        for fname in model_fnames:
            exists = fname in contents
            fail_msg = "{} is not in {}; {}".format(fname, _proj_path, format_incorrect_info)
            self.assertTrue(exists, fail_msg)

            loc = _join(_proj_path, fname)
            isfile = _isfile(loc)
            fail_msg = "{} is not a file; {}".format(loc, format_incorrect_info)
            self.assertTrue(isfile, fail_msg)

        self._log_method_end(method_name)


class TestBlendProject(_TestCmd):
    """Tests for the "aid-post project" command."""

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        _rmtree(_proj_path, ignore_errors=True)
        _copytree(_default_proj_path, _proj_path, dirs_exist_ok=True)
        self._backup_app_data()

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        _rmtree(_proj_path, ignore_errors=True)
        self._restore_app_data()

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        self._log_method_start(method_name)

        cmd = "aid-post project {}".format(_proj_path)
        instr = ""
        thread = _FuncThread(target=_run_cmd, args=[cmd, instr])
        thread.start()
        exit_code, out, err = thread.join(_timeout)
        timed_out = thread.is_alive()

        self._log_cmdout(cmd, "stdout", out)
        self._log_cmdout(cmd, "stderr", err)

        fail_msg = 'Running "{}" results in a timeout'.format(cmd)
        self.assertTrue(timed_out is False, fail_msg)

        fail_msg = 'Running "{}" results in an unexpected exit code: {}'.format(cmd, exit_code)
        self.assertTrue(exit_code == 0, fail_msg)

        status = _load_json(_start_status_loc)
        key = "project_path"
        value = status[key]
        value = str(value)
        path_correct = value == _proj_path
        fail_msg = "Config {} key {} has value {} but not the expected {}".format(
            _start_status_loc, key, value, _proj_path
        )
        self.assertTrue(path_correct, fail_msg)

        self._log_method_end(method_name)


class TestBlendFrags(_TestCmd):
    """Tests for the "aid-post frags" command."""

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        _rmtree(_frags_path, ignore_errors=True)
        _copytree(_default_frags_path, _frags_path, dirs_exist_ok=True)
        self._backup_app_data()

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        _rmtree(_frags_path, ignore_errors=True)
        self._restore_app_data()

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        self._log_method_start(method_name)

        cmd = "aid-post frags {}".format(_frags_path)
        instr = ""
        thread = _FuncThread(target=_run_cmd, args=[cmd, instr])
        thread.start()
        exit_code, out, err = thread.join(_timeout)
        timed_out = thread.is_alive()

        self._log_cmdout(cmd, "stdout", out)
        self._log_cmdout(cmd, "stderr", err)

        fail_msg = 'Running "{}" results in a timeout'.format(cmd)
        self.assertTrue(timed_out is False, fail_msg)

        fail_msg = 'Running "{}" results in an unexpected exit code: {}'.format(cmd, exit_code)
        self.assertTrue(exit_code == 0, fail_msg)

        status = _load_json(_start_status_loc)
        key = "frags_path"
        value = status[key]
        value = str(value)
        path_correct = value == _frags_path
        fail_msg = "Config {} key {} has value {} but not the expected {}".format(
            _start_status_loc, key, value, _frags_path
        )
        self.assertTrue(path_correct, fail_msg)

        self._log_method_end(method_name)


class TestBlendStart(_TestCmd):
    """Tests for the "aid-post start" command."""

    def setUp(self):
        """Sets up before the tests."""
        super().setUp()
        self._backup_app_data()

        _rmtree(_frags_path, ignore_errors=True)
        _rmtree(_proj_path, ignore_errors=True)
        _copytree(_default_frags_path, _frags_path)
        _copytree(_default_proj_path, _proj_path)

        start_status = _load_json(_start_status_loc)
        start_status["frags_path"] = _frags_path
        start_status["project_path"] = _proj_path
        _save_json(start_status, _start_status_loc)

    def tearDown(self):
        """Tears down after the tests."""
        super().tearDown()
        self._restore_app_data()

        _rmtree(_frags_path, ignore_errors=True)
        _rmtree(_proj_path, ignore_errors=True)

    def test_norm(self):
        """Tests the normal use case."""
        method_name = self.test_norm.__name__
        self._log_method_start(method_name)

        cmd = "aid-post start"
        instr = "\n"
        thread = _FuncThread(target=_run_cmd, args=[cmd, instr])
        thread.start()
        exit_code, out, err = thread.join(_timeout)
        timed_out = thread.is_alive()

        self._log_cmdout(cmd, "stdout", out)
        self._log_cmdout(cmd, "stderr", err)

        fail_msg = 'Running "{}" results in a timeout'.format(cmd)
        self.assertTrue(timed_out is False, fail_msg)

        fail_msg = 'Running "{}" results in an unexpected exit code: {}'.format(cmd, exit_code)
        self.assertTrue(exit_code == 0, fail_msg)

        format_incorrect_info = "results format incorrect"

        isdir = _isdir(_proj_path)
        fail_msg = "{} is not a directory; {}".format(_proj_path, format_incorrect_info)
        self.assertTrue(isdir, fail_msg)

        fnames = ["blenders_config.json", "log.txt"]

        contents = _listdir(_proj_path)

        for fname in fnames:
            exists = fname in contents
            fail_msg = "{} is not in {}; {}".format(fname, _proj_path, format_incorrect_info)
            self.assertTrue(exists, fail_msg)

            loc = _join(_proj_path, fname)
            isfile = _isfile(loc)
            fail_msg = "{} is not a file; {}".format(loc, format_incorrect_info)
            self.assertTrue(isfile, fail_msg)

        regexs_exist = [
            _re_compile(r"Blended-From-.*-Time-.*\.jpg"),
            _re_compile(r"Frags-From-.*-Time-.*\.jpg"),
            _re_compile(r"Frag-Locations-From-.*-Time-.*\.txt"),
        ]

        for regex in regexs_exist:
            has_matches = False

            for fname in contents:
                matched = bool(regex.match(fname))

                if matched:
                    has_matches = True
                    break

            # end for

            fail_msg = "File name pattern {} is not found in {}; {}".format(
                str(regex), _proj_path, format_incorrect_info
            )
            self.assertTrue(has_matches, fail_msg)
        # end for

        self._log_method_end(method_name)


def main():
    """Runs this module as an executable."""
    unittest.main(verbosity=1)


if __name__ == "__main__":
    main()
