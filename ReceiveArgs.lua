--ReceiveArgs.lua
local reaper = reaper

local time_precise = reaper.time_precise
local defer = reaper.defer
local GetExtState = reaper.GetExtState
local DeleteExtState = reaper.DeleteExtState
local SetExtState = reaper.SetExtState

local t_unpack = table.unpack

local SECTION <const> = 'reargum'
local LOCK_KEY <const> = 'lock'
local BUFFER_KEY <const> = 'buffer'
local DONE_KEY <const> = 'done'

local reargum = {}
function reargum.get_args(
	callback, 	---@param callback fun(...): any script as a function reference, e.g. its main(...) function. Must receive args.
	total_args, ---@param total_args number how many args ReceiveArgs should expect
	timeout,	---@param timeout? number when to give up, seconds
	on_timeout ---@param on_timeout? fun(...): any what to do if ReceiveArgs timest out, function reference
)
	local THIS_GUID <const> = reaper.genGuid()

	local args = {}
	local i = -1
	local start_time = timeout and time_precise()
	local lock_acquired = false

	local function loop()
		if timeout and time_precise() - start_time >= timeout then
			return
				lock_acquired
					and GetExtState(SECTION, LOCK_KEY) == THIS_GUID
					and DeleteExtState(SECTION, LOCK_KEY, false),
				on_timeout
					and on_timeout(t_unpack(args))
		end

		if not lock_acquired and GetExtState(SECTION, LOCK_KEY) == "" then
			SetExtState(SECTION, LOCK_KEY, THIS_GUID, false)
			lock_acquired = true
		end

		if lock_acquired then
			if i == -1 then
				DeleteExtState(SECTION, BUFFER_KEY, false)
				DeleteExtState(SECTION, DONE_KEY, false)
				i = i + 1
			end

			if GetExtState(SECTION, DONE_KEY) ~= "" then
				args[#args + 1] = GetExtState(SECTION, BUFFER_KEY)
				DeleteExtState(SECTION, BUFFER_KEY, false)
				DeleteExtState(SECTION, DONE_KEY, false)
				i = i + 1
			end

			if i >= total_args then
				return GetExtState(SECTION, LOCK_KEY) == THIS_GUID
					and DeleteExtState(SECTION, LOCK_KEY, false),
					callback(t_unpack(args))
			end
		end

		defer(loop)
	end

	reaper.atexit(function()
		DeleteExtState(SECTION, BUFFER_KEY, false)
		DeleteExtState(SECTION, DONE_KEY, false)
		if GetExtState(SECTION, LOCK_KEY) ~= THIS_GUID then return end
		DeleteExtState(SECTION, LOCK_KEY, false)
	end)

	loop()
end

return reargum
