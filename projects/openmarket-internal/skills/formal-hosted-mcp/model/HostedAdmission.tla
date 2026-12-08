---- MODULE HostedAdmission ----
EXTENDS Naturals, FiniteSets

CONSTANTS Keys, PerKeyRequests, Kinds, RequestCap, DataPerKey, DataPerAccount,
          SyncSlot, ReleaseInFinally, HoldBound

VARIABLES req, reqSlots, dataKey, dataAccount

vars == <<req, reqSlots, dataKey, dataAccount>>

Reqs == Keys \X (1..PerKeyRequests)
KeyOf(r) == r[1]
Live(r) == req[r].work \in {"checked", "running"}

Init ==
  /\ req = [r \in Reqs |-> [phase |-> "idle", kind |-> "data", work |-> "none",
                            slot |-> FALSE, data |-> FALSE, cut |-> FALSE]]
  /\ reqSlots = [k \in Keys |-> 0]
  /\ dataKey = [k \in Keys |-> 0]
  /\ dataAccount = 0

Enter(r, kind) ==
  /\ req[r].phase = "idle"
  /\ reqSlots[KeyOf(r)] < RequestCap
  /\ reqSlots' = [reqSlots EXCEPT ![KeyOf(r)] = @ + 1]
  /\ req' = [req EXCEPT ![r].phase = "in", ![r].kind = kind, ![r].slot = TRUE]
  /\ UNCHANGED <<dataKey, dataAccount>>

DataRoom(k) == dataKey[k] < DataPerKey /\ dataAccount < DataPerAccount

Start(r) ==
  /\ req[r].phase = "in" /\ req[r].work = "none"
  /\ IF req[r].kind = "other"
     THEN /\ req' = [req EXCEPT ![r].work = "running"]
          /\ UNCHANGED <<dataKey, dataAccount>>
     ELSE IF SyncSlot
     THEN /\ DataRoom(KeyOf(r))
          /\ dataKey' = [dataKey EXCEPT ![KeyOf(r)] = @ + 1]
          /\ dataAccount' = dataAccount + 1
          /\ req' = [req EXCEPT ![r].work = "running", ![r].data = TRUE]
     ELSE /\ DataRoom(KeyOf(r))
          /\ req' = [req EXCEPT ![r].work = "checked"]
          /\ UNCHANGED <<dataKey, dataAccount>>
  /\ UNCHANGED reqSlots

Increment(r) ==
  /\ req[r].work = "checked"
  /\ dataKey' = [dataKey EXCEPT ![KeyOf(r)] = @ + 1]
  /\ dataAccount' = dataAccount + 1
  /\ req' = [req EXCEPT ![r].work = "running", ![r].data = TRUE]
  /\ UNCHANGED reqSlots

Cut(r) ==
  /\ req[r].phase = "in" /\ req[r].work = "running" /\ ~req[r].cut
  /\ req' = [req EXCEPT ![r].cut = TRUE]
  /\ UNCHANGED <<reqSlots, dataKey, dataAccount>>

Bound(r) ==
  /\ HoldBound /\ req[r].cut /\ req[r].slot /\ req[r].work = "running"
  /\ req' = [req EXCEPT ![r].slot = FALSE]
  /\ reqSlots' = [reqSlots EXCEPT ![KeyOf(r)] = @ - 1]
  /\ UNCHANGED <<dataKey, dataAccount>>

Finish(r, threw) ==
  /\ req[r].work = "running"
  /\ LET frees == req[r].data /\ (ReleaseInFinally \/ ~threw) IN
     /\ dataKey' = [dataKey EXCEPT ![KeyOf(r)] = IF frees THEN @ - 1 ELSE @]
     /\ dataAccount' = IF frees THEN dataAccount - 1 ELSE dataAccount
  /\ reqSlots' = [reqSlots EXCEPT ![KeyOf(r)] = IF req[r].slot THEN @ - 1 ELSE @]
  /\ req' = [req EXCEPT ![r].phase = "done", ![r].work = "done", ![r].slot = FALSE, ![r].data = FALSE]

Next ==
  \E r \in Reqs :
    \/ \E kind \in Kinds : Enter(r, kind)
    \/ Start(r) \/ Increment(r) \/ Cut(r) \/ Bound(r)
    \/ \E threw \in BOOLEAN : Finish(r, threw)

Spec == Init /\ [][Next]_vars

RunningData(k) == Cardinality({r \in Reqs : KeyOf(r) = k /\ req[r].data})
DataWithinCaps ==
  /\ \A k \in Keys : RunningData(k) <= DataPerKey
  /\ Cardinality({r \in Reqs : req[r].data}) <= DataPerAccount
DataCountsExact ==
  /\ \A k \in Keys : dataKey[k] = RunningData(k)
  /\ dataAccount = Cardinality({r \in Reqs : req[r].data})
LiveWorkWithinRequestCap == \A k \in Keys : Cardinality({r \in Reqs : KeyOf(r) = k /\ Live(r)}) <= RequestCap
====
