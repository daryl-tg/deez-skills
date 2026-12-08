---- MODULE HostedCalls ----
EXTENDS Naturals, FiniteSets

CONSTANTS CallerKey, DaemonDedupes, DaemonStalls, MaxLosses, MaxTradeAttempts, GateOnHostedName, UnscopedCheck

VARIABLES phase, inflight, losses, effects, attempts, orders, uncertain, ghost

vars == <<phase, inflight, losses, effects, attempts, orders, uncertain, ghost>>

Tokens == {"read", "chart", "trade", "unscoped"}
Tools == {"order_place", "chart_write", "daemon_change"}

Init ==
  /\ phase = "idle" /\ inflight = 0 /\ losses = 0 /\ effects = 0
  /\ attempts = 0 /\ orders = {} /\ uncertain = FALSE
  /\ ghost = [tradeWithoutScope |-> FALSE, daemonUnscoped |-> FALSE]

Kept(n) == IF CallerKey THEN 0 ELSE n

SendFirst ==
  /\ phase = "idle"
  /\ phase' = "sent1" /\ inflight' = inflight + 1
  /\ UNCHANGED <<losses, effects, attempts, orders, uncertain, ghost>>

DaemonTakes ==
  /\ inflight > 0
  /\ inflight' = inflight - 1
  /\ effects' = IF DaemonDedupes /\ effects > 0 THEN effects ELSE effects + 1
  /\ phase' = CASE phase = "sent1" -> "done"
                [] phase = "sent2" -> "done2"
                [] OTHER -> phase
  /\ UNCHANGED <<losses, attempts, orders, uncertain, ghost>>

Lose ==
  /\ inflight > 0 /\ losses < MaxLosses
  /\ inflight' = inflight - 1 /\ losses' = losses + 1
  /\ UNCHANGED <<phase, effects, attempts, orders, uncertain, ghost>>

AcceptTimeout ==
  /\ phase \in {"sent1", "sent2"}
  /\ DaemonStalls \/ inflight = 0
  /\ IF phase = "sent1"
     THEN phase' = "sent2" /\ inflight' = inflight + 1
     ELSE phase' = "offline" /\ UNCHANGED inflight
  /\ UNCHANGED <<losses, effects, attempts, orders, uncertain, ghost>>

TradeAttempt ==
  /\ attempts < MaxTradeAttempts
  /\ attempts = 0 \/ uncertain
  /\ attempts' = attempts + 1
  /\ orders' = orders \cup {Kept(attempts + 1)}
  /\ uncertain' \in BOOLEAN
  /\ UNCHANGED <<phase, inflight, losses, effects, ghost>>

Needs(tool) ==
  IF GateOnHostedName
  THEN CASE tool = "order_place" -> "trade" [] OTHER -> "chart"
  ELSE "chart"

Admitted(held, tool) ==
  /\ Needs(tool) \in held
  /\ (UnscopedCheck /\ tool = "daemon_change") => "unscoped" \notin held

Gate ==
  \E held \in SUBSET Tokens, tool \in Tools :
    /\ Admitted(held, tool)
    /\ ghost' = [ghost EXCEPT
         !.tradeWithoutScope = @ \/ (tool = "order_place" /\ "trade" \notin held),
         !.daemonUnscoped = @ \/ (tool = "daemon_change" /\ "unscoped" \in held)]
    /\ UNCHANGED <<phase, inflight, losses, effects, attempts, orders, uncertain>>

Next == SendFirst \/ DaemonTakes \/ Lose \/ AcceptTimeout \/ TradeAttempt \/ Gate

Spec == Init /\ [][Next]_vars

ForwardStoredOnce == effects <= 1
OneOrderPerIntent == Cardinality(orders) <= 1
TradeNeedsTradeScope == ~ghost.tradeWithoutScope
UnscopedNeverReachesDaemon == ~ghost.daemonUnscoped
====
