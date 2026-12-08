---- MODULE HostedDayCap ----
EXTENDS Naturals

CONSTANTS Limit, MaxCalls, MaxRestarts, MaxHardStops, MaxStoreFaults, CallsWhileLoading, RefuseUnloaded

VARIABLES stored, up, used, written, load, admitted, restarts, hardStops, faults

vars == <<stored, up, used, written, load, admitted, restarts, hardStops, faults>>

Max(a, b) == IF a >= b THEN a ELSE b

Init ==
  /\ stored = 0 /\ up = TRUE /\ used = 0 /\ written = 0 /\ load = "loading"
  /\ admitted = 0 /\ restarts = 0 /\ hardStops = 0 /\ faults = 0

LoadOk ==
  /\ up /\ load \in {"loading", "failed"}
  /\ used' = used + stored /\ written' = stored /\ load' = "loaded"
  /\ UNCHANGED <<stored, up, admitted, restarts, hardStops, faults>>

LoadFail ==
  /\ up /\ load = "loading" /\ faults < MaxStoreFaults
  /\ faults' = faults + 1 /\ load' = "failed"
  /\ UNCHANGED <<stored, up, used, written, admitted, restarts, hardStops>>

Call ==
  /\ up /\ admitted < MaxCalls
  /\ load = "loading" => CallsWhileLoading
  /\ RefuseUnloaded => load = "loaded"
  /\ used < Limit
  /\ used' = used + 1 /\ admitted' = admitted + 1
  /\ UNCHANGED <<stored, up, written, load, restarts, hardStops, faults>>

Flush ==
  /\ up /\ load = "loaded" /\ used > written
  /\ stored' = Max(stored, used) /\ written' = used
  /\ UNCHANGED <<up, used, load, admitted, restarts, hardStops, faults>>

Stop ==
  /\ up /\ restarts < MaxRestarts
  /\ load = "loaded" => used = written
  /\ up' = FALSE /\ restarts' = restarts + 1
  /\ UNCHANGED <<stored, used, written, load, admitted, hardStops, faults>>

HardStop ==
  /\ up /\ restarts < MaxRestarts /\ hardStops < MaxHardStops
  /\ up' = FALSE /\ restarts' = restarts + 1 /\ hardStops' = hardStops + 1
  /\ UNCHANGED <<stored, used, written, load, admitted, faults>>

Start ==
  /\ ~up
  /\ up' = TRUE /\ used' = 0 /\ written' = 0 /\ load' = "loading"
  /\ UNCHANGED <<stored, admitted, restarts, hardStops, faults>>

Next == LoadOk \/ LoadFail \/ Call \/ Flush \/ Stop \/ HardStop \/ Start

Spec == Init /\ [][Next]_vars

DayCapHolds == admitted <= Limit
====
