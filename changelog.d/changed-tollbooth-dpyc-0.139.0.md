- tollbooth-dpyc 0.138.0 → 0.139.0. OpenTimestamps ledger notarization is
  removed: the tools `notarize_ledger`, `get_notarization_proof` and
  `list_notarizations`, the modules `tollbooth.ots` and
  `tollbooth.tools.notarization`, the `OperatorRuntime` and `TollboothConfig`
  arguments `ots_enabled` and `ots_calendars` (passing either now raises
  TypeError), and the empty `ots` extra. This operator did not pass those
  arguments, import those modules, or name those tools.
