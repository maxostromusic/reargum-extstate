# reargum-extstate

Not what you thought; this is **rea**[per]**argum**[ents], a relay for passing arguments to an instance of *ReaScript* (currently Lua). Warning: this implementation is a ridiculous workaround that actually works (because physics).

Current version works on **Windows** out-of-the box. Can run on any OS with minimal tweaks—leaving that for you, pull requests are very well welcome.

## Usage/Lua side
```Lua
local reargum = require'ReceiveArgs.lua'

reargum.get_args(
	my_script, 		-- script as a function reference, e.g. its main() function
	TOTAL_ARGS,		-- how many args ReceiveArgs should expect
	TIMEOUT,		-- [optional] when to give up, seconds
	on_timeout		-- [optional] what to do if ReceiveArgs timest out, function reference
)
```
## Usage/Python side
### Via command:
```PowerShell
py -m SendArgs --noactivate test greg
```
### Via Python scripts:
***Warning***: *Source-defined values always win; keyword arguments serve as a fill-in*
#### Multiple string arguments as *args:
```Python
import SendArgs
SendArgs.launch(
	'--nonewinst'
	'test',
	'greg',
    nonewinst=False,	# no effect here: overridden by this `auto`
    noactivate=True,
    startscript='Tester.lua'
)
```
#### Single string argument:
```Python
import SendArgs

#A
SendArgs.launch(
    '--nonewinst test greg',
    nonewinst=False,	# no effect here: overridden by this `auto`
    noactivate=True,
    startscript='Tester.lua'
)

#B
SendArgs.launch(
    _cmd='--nonewinst test greg',
    nonewinst=False,	# no effect here: overridden by this `_cmd`
    noactivate=True,
    startscript='Tester.lua'
)
```
#### Single tuple argument:
```Python
import SendArgs

#A
SendArgs.launch(
	('--nonewinst', 'test', 'greg'),
	nonewinst=False,	# no effect here: overridden by this `auto`
	noactivate=True,
	startscript='Tester.lua'
)
#B
SendArgs.launch(
	_tolist=('--nonewinst', 'test', 'greg'),
	nonewinst=False,	# no effect here: overridden by this `_tolist`
	noactivate=True,
	startscript='Tester.lua'
)
```
#### Single list argument:
```Python
import SendArgs

#A
SendArgs.launch(
	['--nonewinst', 'test', 'greg'],
	nonewinst=False,	# no effect here: overridden by this `auto`
	noactivate=True,
	startscript='Tester.lua'
)
#B
SendArgs.launch(
	_tolist=['--nonewinst', 'test', 'greg'],
	nonewinst=True,		# no effect here: overridden by this `_tolist`
	noactivate=True,
	startscript='Tester.lua'
)
```
#### argparse.Namespace object:
```Python
import argparse, SendArgs
ns = argparse.Namespace()
ns.args = ['test', 'greg'] # notice you don't want to pass the switches here
ns.nonewinst = True # here they are
ns.noactivate = False
ns.startscript = 'Tester.lua'

#A:
SendArgs.launch(
    ns,
    nonewinst=False,   		 # no effect here: overridden by ns
    noactivate=True,		 # no effect here: overridden by ns
    startscript='Tester.lua' # no effect here: overridden by ns
)

#B:
SendArgs.launch(
	_namespace=ns
    nonewinst=False,   		 # no effect here: overridden by ns
    noactivate=True,		 # no effect here: overridden by ns
    startscript='Tester.lua' # no effect here: overridden by ns
)
```
#### Script arguments:
```Python
import sys, SendArgs
SendArgs.launch(
    _argv=sys.argv,
    nonewinst=False,		  # no effect if present in sys.argv
    noactivate=True,		  # no effect if present in sys.argv
    startscript='Tester.lua'  # no effect if present in sys.argv
)
```
