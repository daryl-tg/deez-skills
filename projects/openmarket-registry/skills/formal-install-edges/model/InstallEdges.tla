---- MODULE InstallEdges ----
EXTENDS Naturals, FiniteSets

CONSTANTS Devices, Accounts, MaxEdges, MaxInstalls, MaxLosses, MaxDups, MaxRelogins,
          UniqueIndex, DuplicateKeyRetry, CloseChecksAccount, UninstallWaitsForReceipt, MaxUninstalls, CatchUpOn

ASSUME Cardinality(Accounts) >= 1

Edges == 1..MaxEdges
NoEdge == 0
NoAccount == "-"

VARIABLES edges, held, login, handle, queue, swept, reqs, resps,
          installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft

vars == <<edges, held, login, handle, queue, swept, reqs, resps,
          installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

OpenReq(d, a, cu) ==
  [t |-> "open", d |-> d, e |-> NoEdge, acct |-> a, ph |-> "match",
   retry |-> IF DuplicateKeyRetry THEN 1 ELSE 0, cu |-> cu, n |-> 1]

CloseReq(d, e, a) ==
  [t |-> "close", d |-> d, e |-> e, acct |-> a, ph |-> "match", retry |-> 0, cu |-> FALSE, n |-> 1]

OpenResp(m, e) == [t |-> "openr", d |-> m.d, e |-> e, cu |-> m.cu]
CloseResp(m) == [t |-> "closer", d |-> m.d, e |-> m.e, cu |-> FALSE]

OpenEdgesOf(a) == {e \in Edges : edges[e].st = "open" /\ edges[e].acct = a}
FreeEdge == CHOOSE e \in Edges : edges[e].st = "free" /\ \A f \in Edges : edges[f].st = "free" => e <= f
HasFreeEdge == \E e \in Edges : edges[e].st = "free"
HoldsEdge(e) == \E d \in Devices : held[d] /\ (handle[d] = e \/ \E r \in resps : r.t = "openr" /\ r.d = d /\ r.e = e)

Init ==
  /\ edges = [e \in Edges |-> [st |-> "free", acct |-> NoAccount, closer |-> NoAccount]]
  /\ held = [d \in Devices |-> FALSE]
  /\ login = [d \in Devices |-> CHOOSE a \in Accounts : TRUE]
  /\ handle = [d \in Devices |-> NoEdge]
  /\ queue = [d \in Devices |-> {}]
  /\ swept = [d \in Devices |-> FALSE]
  /\ reqs = {}
  /\ resps = {}
  /\ installsLeft = MaxInstalls
  /\ lossesLeft = MaxLosses
  /\ dupsLeft = MaxDups
  /\ reloginsLeft = MaxRelogins
  /\ closedHeld = FALSE
  /\ keyFailed = FALSE
  /\ uninstallsLeft = MaxUninstalls

Install(d) ==
  /\ installsLeft > 0
  /\ ~held[d]
  /\ held' = [held EXCEPT ![d] = TRUE]
  /\ handle' = [handle EXCEPT ![d] = NoEdge]
  /\ reqs' = reqs \cup {OpenReq(d, login[d], FALSE)}
  /\ installsLeft' = installsLeft - 1
  /\ UNCHANGED <<edges, login, queue, swept, resps, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

Uninstall(d) ==
  /\ held[d]
  /\ uninstallsLeft > 0
  /\ uninstallsLeft' = uninstallsLeft - 1
  /\ UninstallWaitsForReceipt =>
       /\ ~\E m \in reqs : m.t = "open" /\ m.d = d
       /\ ~\E r \in resps : r.t = "openr" /\ r.d = d
  /\ held' = [held EXCEPT ![d] = FALSE]
  /\ queue' = [queue EXCEPT ![d] = IF handle[d] = NoEdge THEN @ ELSE @ \cup {handle[d]}]
  /\ handle' = [handle EXCEPT ![d] = NoEdge]
  /\ UNCHANGED <<edges, login, swept, reqs, resps, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed>>

Relogin(d) ==
  /\ reloginsLeft > 0
  /\ \E a \in Accounts : a /= login[d] /\ login' = [login EXCEPT ![d] = a]
  /\ reloginsLeft' = reloginsLeft - 1
  /\ UNCHANGED <<edges, held, handle, queue, swept, reqs, resps, installsLeft, lossesLeft, dupsLeft, closedHeld, keyFailed, uninstallsLeft>>

CatchUp(d) ==
  /\ CatchUpOn
  /\ held[d]
  /\ ~swept[d]
  /\ ~\E m \in reqs : m.t = "open" /\ m.cu /\ m.d = d
  /\ ~\E r \in resps : r.t = "openr" /\ r.cu /\ r.d = d
  /\ reqs' = reqs \cup {OpenReq(d, login[d], TRUE)}
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, resps, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

SendRetract(d, e) ==
  /\ e \in queue[d]
  /\ ~\E m \in reqs : m.t = "close" /\ m.d = d /\ m.e = e
  /\ ~\E r \in resps : r.t = "closer" /\ r.d = d /\ r.e = e
  /\ reqs' = reqs \cup {CloseReq(d, e, login[d])}
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, resps, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

RecvOpenResp(r) ==
  /\ r \in resps /\ r.t = "openr"
  /\ handle' = [handle EXCEPT ![r.d] = IF held[r.d] /\ r.e /= NoEdge THEN r.e ELSE @]
  /\ swept' = [swept EXCEPT ![r.d] = IF r.cu THEN TRUE ELSE @]
  /\ resps' = resps \ {r}
  /\ UNCHANGED <<edges, held, login, queue, reqs, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

RecvCloseResp(r) ==
  /\ r \in resps /\ r.t = "closer"
  /\ queue' = [queue EXCEPT ![r.d] = @ \ {r.e}]
  /\ resps' = resps \ {r}
  /\ UNCHANGED <<edges, held, login, handle, swept, reqs, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

Match(m) ==
  /\ m \in reqs /\ m.t = "open" /\ m.ph = "match"
  /\ \/ /\ OpenEdgesOf(m.acct) /= {}
        /\ \E e \in OpenEdgesOf(m.acct) :
             /\ reqs' = reqs \ {m}
             /\ resps' = resps \cup {OpenResp(m, e)}
     \/ /\ OpenEdgesOf(m.acct) = {}
        /\ reqs' = (reqs \ {m}) \cup {[m EXCEPT !.ph = "insert"]}
        /\ resps' = resps
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

Insert(m) ==
  /\ m \in reqs /\ m.t = "open" /\ m.ph = "insert"
  /\ \/ /\ UniqueIndex /\ OpenEdgesOf(m.acct) /= {}
        /\ \/ /\ m.retry > 0
              /\ reqs' = (reqs \ {m}) \cup {[m EXCEPT !.ph = "match", !.retry = 0]}
              /\ resps' = resps
              /\ keyFailed' = keyFailed
           \/ /\ m.retry = 0
              /\ reqs' = reqs \ {m}
              /\ resps' = resps \cup {OpenResp(m, NoEdge)}
              /\ keyFailed' = TRUE
        /\ edges' = edges
     \/ /\ ~(UniqueIndex /\ OpenEdgesOf(m.acct) /= {})
        /\ HasFreeEdge
        /\ edges' = [edges EXCEPT ![FreeEdge] = [st |-> "open", acct |-> m.acct, closer |-> NoAccount]]
        /\ reqs' = reqs \ {m}
        /\ resps' = resps \cup {OpenResp(m, FreeEdge)}
        /\ keyFailed' = keyFailed
  /\ UNCHANGED <<held, login, handle, queue, swept, installsLeft, lossesLeft, dupsLeft, reloginsLeft, closedHeld, uninstallsLeft>>

CloseEdge(m) ==
  /\ m \in reqs /\ m.t = "close"
  /\ LET matches == edges[m.e].st = "open" /\ (~CloseChecksAccount \/ edges[m.e].acct = m.acct)
     IN /\ edges' = IF matches
                      THEN [edges EXCEPT ![m.e] = [@ EXCEPT !.st = "closed", !.closer = m.acct]]
                      ELSE edges
        /\ closedHeld' = (closedHeld \/ (matches /\ HoldsEdge(m.e)))
  /\ reqs' = reqs \ {m}
  /\ resps' = resps \cup {CloseResp(m)}
  /\ UNCHANGED <<held, login, handle, queue, swept, installsLeft, lossesLeft, dupsLeft, reloginsLeft, keyFailed, uninstallsLeft>>

LoseReq(m) ==
  /\ lossesLeft > 0
  /\ m \in reqs
  /\ \/ /\ m.ph = "match"
        /\ resps' = resps
     \/ /\ m.t = "open" /\ m.ph = "insert"
        /\ resps' = resps \cup {OpenResp(m, NoEdge)}
  /\ reqs' = reqs \ {m}
  /\ lossesLeft' = lossesLeft - 1
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, installsLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

LoseResp(r) ==
  /\ lossesLeft > 0
  /\ r \in resps
  /\ resps' = resps \ {r}
  /\ lossesLeft' = lossesLeft - 1
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, reqs, installsLeft, dupsLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

DupReq(m) ==
  /\ dupsLeft > 0
  /\ m \in reqs /\ m.ph = "match" /\ m.n = 1
  /\ reqs' = reqs \cup {[m EXCEPT !.n = 2]}
  /\ dupsLeft' = dupsLeft - 1
  /\ UNCHANGED <<edges, held, login, handle, queue, swept, resps, installsLeft, lossesLeft, reloginsLeft, closedHeld, keyFailed, uninstallsLeft>>

ServerStep == \E m \in reqs : Match(m) \/ Insert(m) \/ CloseEdge(m)
DeviceRecvStep == \E r \in resps : RecvOpenResp(r) \/ RecvCloseResp(r)
RetractStep == \E d \in Devices, e \in Edges : SendRetract(d, e)
CatchUpStep == \E d \in Devices : CatchUp(d)

Next ==
  \/ \E d \in Devices : Install(d) \/ Uninstall(d) \/ Relogin(d)
  \/ ServerStep \/ DeviceRecvStep \/ RetractStep \/ CatchUpStep
  \/ \E m \in reqs : LoseReq(m) \/ DupReq(m)
  \/ \E r \in resps : LoseResp(r)

Spec == Init /\ [][Next]_vars
        /\ WF_vars(ServerStep) /\ WF_vars(DeviceRecvStep)
        /\ WF_vars(RetractStep) /\ WF_vars(CatchUpStep)

UniqueOpen == \A a \in Accounts : Cardinality(OpenEdgesOf(a)) <= 1

NoForeignClose == \A e \in Edges : edges[e].st = "closed" => edges[e].closer = edges[e].acct

RetractionNeverClosesHeld == ~closedHeld

OpenAnswered == ~keyFailed

AllReleased == \A d \in Devices : ~held[d]
NoneOpen == \A e \in Edges : edges[e].st /= "open"

NoLeak == (<>[]AllReleased) => <>[]NoneOpen

HeldStaysCovered == \A d \in Devices : (<>[](held[d]) => <>[](OpenEdgesOf(login[d]) /= {}))

====
