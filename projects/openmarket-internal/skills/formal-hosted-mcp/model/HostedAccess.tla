---- MODULE HostedAccess ----
EXTENDS Naturals, FiniteSets

CONSTANTS Keys, MaxRevokes, MaxGatewayOutages, MaxTharamineOutages, FlagInit, MaxFlagChanges,
          AccessByAccount, StaleGrace, GatewayProbe, AccessChecks

VARIABLES revoked, gatewayUp, tharamineUp, flagOn, everOn, vcache, acache, afresh,
          revokes, gOut, tOut, flagChanges, ghost

vars == <<revoked, gatewayUp, tharamineUp, flagOn, everOn, vcache, acache, afresh,
          revokes, gOut, tOut, flagChanges, ghost>>

Slots == IF AccessByAccount THEN {"account"} ELSE Keys
SlotOf(k) == IF AccessByAccount THEN "account" ELSE k

Init ==
  /\ revoked = [k \in Keys |-> FALSE]
  /\ gatewayUp = TRUE /\ tharamineUp = TRUE
  /\ flagOn = FlagInit /\ everOn = FlagInit
  /\ vcache = [k \in Keys |-> "none"]
  /\ acache = [s \in Slots |-> "none"]
  /\ afresh = [s \in Slots |-> FALSE]
  /\ revokes = 0 /\ gOut = 0 /\ tOut = 0 /\ flagChanges = 0
  /\ ghost = [refusedValid |-> FALSE, revokedStale |-> FALSE, revokedUncached |-> FALSE,
              servedNeverOn |-> FALSE, flagOffStale |-> FALSE]

Revoke(k) ==
  /\ revokes < MaxRevokes /\ ~revoked[k]
  /\ revoked' = [revoked EXCEPT ![k] = TRUE] /\ revokes' = revokes + 1
  /\ UNCHANGED <<gatewayUp, tharamineUp, flagOn, everOn, vcache, acache, afresh, gOut, tOut, flagChanges, ghost>>

GatewayFlip ==
  /\ \/ gatewayUp /\ gOut < MaxGatewayOutages /\ gOut' = gOut + 1
     \/ ~gatewayUp /\ UNCHANGED gOut
  /\ gatewayUp' = ~gatewayUp
  /\ UNCHANGED <<revoked, tharamineUp, flagOn, everOn, vcache, acache, afresh, revokes, tOut, flagChanges, ghost>>

TharamineFlip ==
  /\ \/ tharamineUp /\ tOut < MaxTharamineOutages /\ tOut' = tOut + 1
     \/ ~tharamineUp /\ UNCHANGED tOut
  /\ tharamineUp' = ~tharamineUp
  /\ UNCHANGED <<revoked, gatewayUp, flagOn, everOn, vcache, acache, afresh, revokes, gOut, flagChanges, ghost>>

FlagFlip ==
  /\ flagChanges < MaxFlagChanges
  /\ flagChanges' = flagChanges + 1
  /\ flagOn' = ~flagOn /\ everOn' = (everOn \/ ~flagOn)
  /\ UNCHANGED <<revoked, gatewayUp, tharamineUp, vcache, acache, afresh, revokes, gOut, tOut, ghost>>

AgeVerify(k) ==
  /\ vcache[k] # "none"
  /\ vcache' = [vcache EXCEPT ![k] = IF @ = "fresh" THEN "stale" ELSE "none"]
  /\ UNCHANGED <<revoked, gatewayUp, tharamineUp, flagOn, everOn, acache, afresh, revokes, gOut, tOut, flagChanges, ghost>>

AgeAccess(s) ==
  /\ acache[s] # "none"
  /\ \/ afresh[s] /\ afresh' = [afresh EXCEPT ![s] = FALSE] /\ UNCHANGED acache
     \/ ~afresh[s] /\ acache' = [acache EXCEPT ![s] = "none"] /\ UNCHANGED afresh
  /\ UNCHANGED <<revoked, gatewayUp, tharamineUp, flagOn, everOn, vcache, revokes, gOut, tOut, flagChanges, ghost>>

VerifyOutcome(k) ==
  IF ~GatewayProbe THEN "ok"
  ELSE IF vcache[k] = "fresh" THEN "ok"
  ELSE IF gatewayUp THEN (IF revoked[k] THEN "rejected" ELSE "ok")
  ELSE IF StaleGrace /\ vcache[k] = "stale" THEN "stale"
  ELSE "unavailable"

AccessOutcome(k) ==
  LET s == SlotOf(k) IN
  IF ~AccessChecks THEN "admitted"
  ELSE IF acache[s] # "none" /\ afresh[s] THEN acache[s]
  ELSE IF tharamineUp THEN (IF revoked[k] THEN "refused" ELSE IF flagOn THEN "admitted" ELSE "refused")
  ELSE IF acache[s] # "none" THEN acache[s]
  ELSE "unavailable"

Request(k) ==
  LET v == VerifyOutcome(k)
      s == SlotOf(k)
      asks == AccessChecks /\ ~(acache[s] # "none" /\ afresh[s]) /\ tharamineUp
      a == AccessOutcome(k)
      served == v \in {"ok", "stale"} /\ a = "admitted"
      staleAccess == AccessChecks /\ ~(acache[s] # "none" /\ afresh[s]) /\ ~tharamineUp
  IN
  /\ vcache' = [vcache EXCEPT ![k] =
                  IF GatewayProbe /\ vcache[k] # "fresh" /\ gatewayUp
                  THEN (IF revoked[k] THEN "none" ELSE "fresh") ELSE @]
  /\ IF v \in {"ok", "stale"} /\ asks
     THEN /\ acache' = [acache EXCEPT ![s] = a]
          /\ afresh' = [afresh EXCEPT ![s] = TRUE]
     ELSE UNCHANGED <<acache, afresh>>
  /\ ghost' = [ghost EXCEPT
       !.refusedValid = @ \/ (v \in {"ok", "stale"} /\ a = "refused" /\ ~revoked[k] /\ flagOn /\ FlagInit /\ MaxFlagChanges = 0),
       !.revokedStale = @ \/ (served /\ revoked[k] /\ v = "stale"),
       !.revokedUncached = @ \/ (served /\ revoked[k] /\ vcache[k] = "none"),
       !.servedNeverOn = @ \/ (served /\ ~everOn),
       !.flagOffStale = @ \/ (served /\ ~flagOn /\ staleAccess)]
  /\ UNCHANGED <<revoked, gatewayUp, tharamineUp, flagOn, everOn, revokes, gOut, tOut, flagChanges>>

Next ==
  \/ \E k \in Keys : Revoke(k) \/ AgeVerify(k) \/ Request(k)
  \/ \E s \in Slots : AgeAccess(s)
  \/ GatewayFlip \/ TharamineFlip \/ FlagFlip

Spec == Init /\ [][Next]_vars

ValidKeyNotRefusedForAnother == ~ghost.refusedValid
RevokedServedOnlyFromCache == ~ghost.revokedUncached
RevokedNotServedStale == ~ghost.revokedStale
NoServiceWithoutFlag == ~ghost.servedNeverOn
FlagOffStopsAfterTtl == ~ghost.flagOffStale
====
