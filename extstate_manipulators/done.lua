--done.lua
local SECTION    <const> = 'reargum'
local DONE_KEY   <const> = 'done'
local TRUTHY_VAL <const> =  '1'
reaper.SetExtState(SECTION, DONE_KEY, TRUTHY_VAL, false)
