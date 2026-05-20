# SendArgs.py
import argparse
import shlex
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, overload

import win32con
import win32event

REAPER_PATH: str = 'reaper'

SCRIPT_DIR: Path = Path(__file__).parent
EXTSTATE_MANIPULATORS_DIR: Path = SCRIPT_DIR / 'extstate_manipulators'
DONE_LUA_PATH: Path = 'done.lua'
CHAR_LUA_PATH_FMT: str = '{char}.lua'

CHAIN_SLEEP_MS: int = 69
CMD_SEP: str = ','

MUTEX_NAME: str = 'Global\\REARGUM_MUTEX'
TIMEOUT_MS: int = 30000
POLL_INTERVAL_MS: int = 50

PARSER = argparse.ArgumentParser()
PARSER.add_argument('--nonewinst', action='store_true', default=None)
PARSER.add_argument('--noactivate', action='store_true', default=None)
PARSER.add_argument('--startscript')
PARSER.add_argument('--sleep', type=int, default=CHAIN_SLEEP_MS, help='Sleep time in milliseconds between chained commands')
PARSER.add_argument('args', nargs=argparse.REMAINDER)

INVALID_PATH_CHARS: dict[str, str] = {
	'<':  'lt',
	'>':  'gt',
	':':  'cl',
	'"':  'dq',
	'/':  'fs',
	'\\': 'bs',
	'|':  'pp',
	'?':  'qm',
	'*':  'as',
	' ':  'sp',
	'-':  'hy',	# reaper hates this as a 1st char in any arg
}

@dataclass
class LaunchResult:
    code: int
    message: str = ""


def _flags(args: argparse.Namespace) -> list[str]:
	f = []

	if getattr(args, 'nonewinst', False):
		f.append('-nonewinst')
	if getattr(args, 'noactivate', False):
		f.append('-noactivate')

	return f


def _extstate_manipulators(arg: str) -> list[str]:
	out = [CHAR_LUA_PATH_FMT.format(char=('^'+c if c.isupper() else INVALID_PATH_CHARS.get(c, c))) for c in arg]
	out.append(str(DONE_LUA_PATH))
	return out


def _chain(
	startscript: str | None,
	flags: list[str],
	extstate_manipulators: list[str],
) -> list[str]:

	args = []
	if startscript:
		args.append(str(startscript))
	args.extend(extstate_manipulators)
	args.extend(flags)

	return args


def _run(
	args_list: list[list[str]],
	sleep_ms: float = CHAIN_SLEEP_MS
) -> LaunchResult:

	mutex = win32event.CreateMutex(None, False, MUTEX_NAME)
	start_time = time.time()

	try:
		while True:
			rc = win32event.WaitForSingleObject(mutex, int(POLL_INTERVAL_MS))
			if rc == win32con.WAIT_OBJECT_0:
				break
			if (time.time() - start_time) >= TIMEOUT_MS / 1000:
				return LaunchResult(1, 'Timeout waiting for system-wide mutex')

		for args in args_list:
			cmd = [str(REAPER_PATH)] + args
			print('Executing command:', cmd)

			proc = subprocess.run(cmd, cwd=EXTSTATE_MANIPULATORS_DIR, capture_output=True)
			if proc.returncode != 0:
				return LaunchResult(proc.returncode, proc.stderr.decode('utf-8'))

			time.sleep(sleep_ms / 1000)

	finally:
		win32event.ReleaseMutex(mutex)

	return LaunchResult(0)


def _launch(args: argparse.Namespace) -> LaunchResult:
	return not (pos := args.args) and LaunchResult(2) or _run(
		[
			_chain(
				args.startscript if i == 0 else None,
				_flags(args),
				_extstate_manipulators(a)
			)
			for i, a in enumerate(pos)
		],

		sleep_ms = getattr(args, 'sleep', CHAIN_SLEEP_MS)
	)


@overload
def launch(*auto: str, nonewinst: bool = False, noactivate: bool = False, startscript: str | None = None) -> LaunchResult: ...

@overload
def launch(auto: list[str] | tuple[str, ...], nonewinst: bool = False, noactivate: bool = False, startscript: str | None = None) -> LaunchResult: ...

@overload
def launch(auto: argparse.Namespace, nonewinst: bool = False, noactivate: bool = False, startscript: str | None = None) -> LaunchResult: ...

def launch(
	*auto: object,
	nonewinst: bool = False,
	noactivate: bool = False,
	startscript: str | None = None,
	_argv: list[str] | None = None,
	_cmd: str | None = None,
	_tolist: Sequence[str] | None = None,
	_namespace: argparse.Namespace | None = None,
) -> LaunchResult:

	if shutil.which(REAPER_PATH) is None:
		return LaunchResult(1, 'REAPER not found in PATH')

	first: str | tuple[str, ...] | list[str] | argparse.Namespace | None = auto and auto[0] or None

	args: argparse.Namespace = (
				_namespace if _namespace
			else first if auto and isinstance(first, argparse.Namespace)
		else PARSER.parse_args(
							_argv if _argv
						else shlex.split(_cmd, posix=True) if _cmd # windows -is [posix] ? works : stillWorks
					else list(_tolist) if _tolist
				else (
						shlex.split(first, posix=True) if len(auto) == 1 and isinstance(first, str)
					else list(first if isinstance(first, (list,tuple)) else auto)
				) if auto
			else []
		)
	)

	args.nonewinst = args.nonewinst if args.nonewinst is not None else nonewinst
	args.noactivate = args.noactivate if args.noactivate is not None else noactivate
	args.startscript = args.startscript if args.startscript is not None else startscript

	return _launch(args)


if __name__ == '__main__':
    result = launch()
    if result.message:
        print(result.message, file=sys.stderr)
    sys.exit(result.code)
