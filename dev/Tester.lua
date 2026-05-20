--Tester.lua
local TOTAL_ARGS <const> = 2
local TIMEOUT <const> = 10000

local RECEIVE_ARGS_LUA <const> = select(2, reaper.get_action_context()):gsub('[^\\]+\\[^\\]+%.lua$', 'ReceiveArgs.lua')

local time_precise = reaper.time_precise
local ShowConsoleMsg = reaper.ShowConsoleMsg

local start_time = time_precise()
local function my_script(...)
	ShowConsoleMsg('\nDuration: ' .. tostring(time_precise() - start_time) .. '\nArgs: ')
	for i = 1, select('#', ...) do
		ShowConsoleMsg(select(i, ...) .. ' ')
	end
end

dofile(RECEIVE_ARGS_LUA).get_args(
	my_script,
	TOTAL_ARGS,
	TIMEOUT,
	function() ShowConsoleMsg'Timeout\n' end
)
