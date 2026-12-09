/* BPR on CLOSED candles only (owner 2026-12-07, see PLAN-LOCK in 21ea): a zone is "known at its close", so the forming candle is left out
   of bprCalc and the newest tested zone's plan cannot appear / vanish / change side while a candle forms. */
PlanLock.closed("bprCalc");
