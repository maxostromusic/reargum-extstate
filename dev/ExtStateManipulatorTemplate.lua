--ExtStateManipulatorTemplate.lua
local reaper = reaper

local SECTION    <const> = 'reargum'
local BUFFER_KEY <const> = 'buffer'

reaper.SetExtState(SECTION, BUFFER_KEY, reaper.GetExtState(SECTION, BUFFER_KEY) .. [[ExtStateManipulatorTemplate]], false)
