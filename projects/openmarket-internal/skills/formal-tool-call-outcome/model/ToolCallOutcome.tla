---- MODULE ToolCallOutcome ----
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS Calls, PoolCalls, YieldCalls, CardCalls, InputCalls, MaxSleeps, MaxRestarts2,
          TODAY, StopGrace, LateListener, RecoverOnLoad, OwnerGoneNeedsPid,
          RecoveryChecksTranscript, SweepSkipsBackground, AbortedSaysNeverRan,
          MergeStepKeepsStaged, InputTimeoutMayHaveRun, UnstoredLateBecomesRow,
          LateDeletedWithPersist

VARIABLES life, lease, ownerLeaseLapsed, t1, graceOver, stage, handler, mem, journal,
          rows, lateOut, lateLanded, t2, carried, sleeps, restarts2

vars == <<life, lease, ownerLeaseLapsed, t1, graceOver, stage, handler, mem, journal,
          rows, lateOut, lateLanded, t2, carried, sleeps, restarts2>>

turnVars == <<t1, graceOver, stage, handler, mem>>
storeVars == <<journal, rows, lateOut, carried>>
procVars == <<life, lease, ownerLeaseLapsed, t2, sleeps, restarts2>>

Background == YieldCalls \cup CardCalls
Inline == Calls \ Background
Terminal == {"settled", "never_ran", "may_have_run"}
Range(s) == {s[i] : i \in DOMAIN s}

Journaled(c) == ~TODAY /\ (c \in Inline \/ ~SweepSkipsBackground)
Awake1 == life.p1 = "alive"
InFlight(c) == stage[c] = "dispatched" /\ handler[c] = "running"
Awaited(c) == InFlight(c) /\ mem[c] = "none"
CanStillSettle(c) == handler[c] = "running" /\ (c \in CardCalls \/ life.p1 # "dead")
Outcomes(c) == IF c \in InputCalls THEN {"result", "threw", "timeout_sent"} ELSE {"result", "threw"}
Interrupted(c) == "may_have_run" \in Range(rows[c]) \cup Range(lateOut[c])
SettledOutcome(c) == "settled" \in Range(rows[c]) \/ "finished_late" \in Range(lateOut[c])
TerminalCount(c) == Len(SelectSeq(rows[c], LAMBDA o : o \in Terminal)) + Len(lateOut[c])
HasTerminal(c) == TerminalCount(c) > 0
IsLate(j) == j \in {"late_result", "late_threw"}

Init ==
  /\ life = [p1 |-> "alive", p2 |-> "off"]
  /\ lease = [holder |-> "p1", expired |-> FALSE]
  /\ ownerLeaseLapsed = FALSE
  /\ t1 = "running"
  /\ graceOver = FALSE
  /\ stage = [c \in Calls |-> "none"]
  /\ handler = [c \in Calls |-> "idle"]
  /\ mem = [c \in Calls |-> "none"]
  /\ journal = [c \in Calls |-> "none"]
  /\ rows = [c \in Calls |-> <<>>]
  /\ lateOut = [c \in Calls |-> <<>>]
  /\ lateLanded = [c \in Calls |-> FALSE]
  /\ t2 = "idle"
  /\ carried = [c \in Calls |-> "none"]
  /\ sleeps = 0
  /\ restarts2 = 0

Stage(c) ==
  /\ Awake1 /\ t1 = "running" /\ stage[c] = "none"
  /\ \A d \in Calls : d < c => stage[d] # "none"
  /\ stage' = [stage EXCEPT ![c] = "staged"]
  /\ UNCHANGED <<t1, graceOver, handler, mem, lateLanded>>
  /\ UNCHANGED storeVars /\ UNCHANGED procVars

Dispatch(c) ==
  /\ Awake1 /\ t1 = "running" /\ stage[c] = "staged"
  /\ \A d \in Calls : d < c => stage[d] # "staged"
  /\ \A d \in Calls \ {c} : InFlight(d) => {c, d} \subseteq PoolCalls
  /\ stage' = [stage EXCEPT ![c] = CASE c \in YieldCalls -> "yielded"
                                     [] c \in CardCalls -> "parked"
                                     [] OTHER -> "dispatched"]
  /\ handler' = [handler EXCEPT ![c] = "running"]
  /\ mem' = IF c \in Background THEN [mem EXCEPT ![c] = "settled"] ELSE mem
  /\ journal' = IF Journaled(c) THEN [journal EXCEPT ![c] = "running"] ELSE journal
  /\ UNCHANGED <<t1, graceOver, rows, lateOut, carried, lateLanded>>
  /\ UNCHANGED procVars

AbortedDispatch(c) ==
  /\ Awake1 /\ t1 = "stopped" /\ stage[c] = "staged"
  /\ stage' = [stage EXCEPT ![c] = "aborted"]
  /\ mem' = [mem EXCEPT ![c] = IF ~TODAY /\ AbortedSaysNeverRan THEN "never_ran" ELSE "may_have_run"]
  /\ UNCHANGED <<t1, graceOver, handler, lateLanded>>
  /\ UNCHANGED storeVars /\ UNCHANGED procVars

AwaitedOutcome(out) ==
  CASE out = "result" -> "settled"
    [] out = "threw" -> IF t1 = "stopped" THEN "may_have_run" ELSE "settled"
    [] out = "timeout_sent" -> IF ~TODAY /\ InputTimeoutMayHaveRun THEN "may_have_run" ELSE "settled"

JournalSettled(out) == IF out = "result" THEN "result" ELSE "threw"
JournalLate(out) == IF out = "result" THEN "late_result" ELSE "late_threw"

Settle(c, out) ==
  /\ handler[c] = "running"
  /\ c \in CardCalls \/ Awake1
  /\ out \in Outcomes(c)
  /\ handler' = [handler EXCEPT ![c] = out]
  /\ IF Awaited(c)
     THEN /\ mem' = [mem EXCEPT ![c] = AwaitedOutcome(out)]
          /\ journal' = IF journal[c] = "running"
                        THEN [journal EXCEPT ![c] = JournalSettled(out)] ELSE journal
          /\ UNCHANGED lateLanded
     ELSE /\ UNCHANGED mem
          /\ lateLanded' = IF c \in Inline /\ out = "result"
                           THEN [lateLanded EXCEPT ![c] = TRUE] ELSE lateLanded
          /\ journal' = CASE journal[c] = "running" -> [journal EXCEPT ![c] = JournalSettled(out)]
                          [] journal[c] = "pending" /\ LateListener -> [journal EXCEPT ![c] = JournalLate(out)]
                          [] OTHER -> journal
  /\ UNCHANGED <<t1, graceOver, stage, rows, lateOut, carried>>
  /\ UNCHANGED procVars

Stop ==
  /\ Awake1 /\ t1 = "running"
  /\ t1' = "stopped"
  /\ IF TODAY \/ ~StopGrace
     THEN /\ mem' = [c \in Calls |-> IF Awaited(c) THEN "may_have_run" ELSE mem[c]]
          /\ journal' = [c \in Calls |-> IF Awaited(c) /\ journal[c] = "running"
                                         THEN "pending" ELSE journal[c]]
     ELSE UNCHANGED <<mem, journal>>
  /\ UNCHANGED <<graceOver, stage, handler, lateLanded, rows, lateOut, carried>>
  /\ UNCHANGED procVars

GraceElapses ==
  /\ ~TODAY /\ StopGrace /\ Awake1 /\ t1 = "stopped" /\ ~graceOver
  /\ graceOver' = TRUE
  /\ mem' = [c \in Calls |-> IF Awaited(c) THEN "still_running" ELSE mem[c]]
  /\ journal' = [c \in Calls |-> IF Awaited(c) THEN "pending" ELSE journal[c]]
  /\ UNCHANGED <<t1, stage, handler, lateLanded, rows, lateOut, carried>>
  /\ UNCHANGED procVars

TurnRow(c) ==
  IF mem[c] # "none" THEN Append(rows[c], mem[c])
  ELSE IF stage[c] = "staged" /\ ~TODAY /\ MergeStepKeepsStaged THEN Append(rows[c], "never_ran")
  ELSE rows[c]

TurnEnds ==
  /\ Awake1 /\ t1 \in {"running", "stopped"}
  /\ \A c \in Calls : ~Awaited(c)
  /\ IF lease.holder = "p1"
     THEN /\ t1' = "saved"
          /\ rows' = [c \in Calls |-> TurnRow(c)]
     ELSE /\ t1' = "lost"
          /\ UNCHANGED rows
  /\ UNCHANGED <<graceOver, stage, handler, mem, lateLanded, journal, lateOut, carried>>
  /\ UNCHANGED procVars

TurnReleases ==
  /\ Awake1 /\ t1 = "saved"
  /\ t1' = "released"
  /\ journal' = [c \in Calls |-> IF journal[c] \in {"running", "result", "threw"} /\ rows[c] # <<>>
                                 THEN "none" ELSE journal[c]]
  /\ lease' = IF lease.holder = "p1" THEN [holder |-> "none", expired |-> FALSE] ELSE lease
  /\ UNCHANGED <<graceOver, stage, handler, mem, lateLanded, rows, lateOut, carried>>
  /\ UNCHANGED <<life, ownerLeaseLapsed, t2, sleeps, restarts2>>

Renew1 ==
  /\ Awake1 /\ t1 \in {"running", "stopped", "saved"}
  /\ lease.holder = "p1" /\ lease.expired
  /\ lease' = [lease EXCEPT !.expired = FALSE]
  /\ UNCHANGED <<life, ownerLeaseLapsed, t2, sleeps, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

Sleep ==
  /\ Awake1 /\ sleeps < MaxSleeps
  /\ life' = [life EXCEPT !.p1 = "paused"]
  /\ sleeps' = sleeps + 1
  /\ UNCHANGED <<lease, ownerLeaseLapsed, t2, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

Wake ==
  /\ life.p1 = "paused"
  /\ life' = [life EXCEPT !.p1 = "alive"]
  /\ UNCHANGED <<lease, ownerLeaseLapsed, t2, sleeps, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

Kill1 ==
  /\ life.p1 \in {"alive", "paused"}
  /\ life' = [life EXCEPT !.p1 = "dead"]
  /\ UNCHANGED <<lease, ownerLeaseLapsed, t2, sleeps, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

WallClockPassesLease ==
  /\ lease.holder = "p1" /\ ~lease.expired /\ life.p1 \in {"paused", "dead"}
  /\ lease' = [lease EXCEPT !.expired = TRUE]
  /\ UNCHANGED <<life, ownerLeaseLapsed, t2, sleeps, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

Start2 ==
  /\ life.p2 = "off"
  /\ life' = [life EXCEPT !.p2 = "alive"]
  /\ UNCHANGED <<lease, ownerLeaseLapsed, t2, sleeps, restarts2>>
  /\ UNCHANGED turnVars /\ UNCHANGED storeVars /\ UNCHANGED lateLanded

Restart2 ==
  /\ life.p2 = "alive" /\ restarts2 < MaxRestarts2
  /\ restarts2' = restarts2 + 1
  /\ t2' = "idle"
  /\ carried' = [c \in Calls |-> "none"]
  /\ lease' = IF lease.holder = "p2" THEN [lease EXCEPT !.expired = TRUE] ELSE lease
  /\ UNCHANGED <<life, ownerLeaseLapsed, sleeps>>
  /\ UNCHANGED turnVars /\ UNCHANGED <<journal, rows, lateOut>> /\ UNCHANGED lateLanded

Swept(c, gone) ==
  /\ RecoverOnLoad /\ gone
  /\ journal[c] \in {"running", "result", "threw", "pending"}

UnstoredAsRow(c, r) == UnstoredLateBecomesRow /\ r = <<>>

SweptJournal(c, gone) ==
  IF ~Swept(c, gone) THEN journal[c]
  ELSE IF journal[c] = "pending" /\ ~UnstoredAsRow(c, rows[c]) THEN "late_threw"
  ELSE "none"

SweptRows(c, gone) ==
  IF ~Swept(c, gone) THEN rows[c]
  ELSE IF journal[c] = "pending"
       THEN IF UnstoredAsRow(c, rows[c]) THEN Append(rows[c], "may_have_run") ELSE rows[c]
  ELSE IF RecoveryChecksTranscript /\ rows[c] # <<>> THEN rows[c]
  ELSE Append(rows[c], IF journal[c] = "result" THEN "settled" ELSE "may_have_run")

Load2 ==
  /\ life.p2 = "alive" /\ t2 = "idle"
  /\ lease.holder \in {"none", "p2"} \/ lease.expired
  /\ lease' = [holder |-> "p2", expired |-> FALSE]
  /\ ownerLeaseLapsed' = (ownerLeaseLapsed \/ (lease.holder = "p1" /\ lease.expired))
  /\ LET gone == IF OwnerGoneNeedsPid THEN life.p1 = "dead" ELSE ownerLeaseLapsed'
         j1 == [c \in Calls |-> SweptJournal(c, gone)]
         r1 == [c \in Calls |-> SweptRows(c, gone)]
         asRow(c) == IsLate(j1[c]) /\ UnstoredAsRow(c, r1[c])
     IN /\ journal' = [c \in Calls |-> IF asRow(c) THEN "none" ELSE j1[c]]
        /\ rows' = [c \in Calls |->
                     IF asRow(c)
                     THEN Append(r1[c], IF j1[c] = "late_result" THEN "settled" ELSE "may_have_run")
                     ELSE r1[c]]
        /\ carried' = [c \in Calls |->
                        IF IsLate(j1[c]) /\ ~asRow(c)
                        THEN IF j1[c] = "late_result" THEN "finished_late" ELSE "may_have_run"
                        ELSE "none"]
  /\ t2' = "loaded"
  /\ UNCHANGED <<life, sleeps, restarts2, lateOut>>
  /\ UNCHANGED turnVars /\ UNCHANGED lateLanded

Persist2 ==
  /\ life.p2 = "alive" /\ t2 = "loaded" /\ lease.holder = "p2"
  /\ lateOut' = [c \in Calls |-> IF carried[c] # "none" THEN Append(lateOut[c], carried[c]) ELSE lateOut[c]]
  /\ journal' = IF LateDeletedWithPersist
                THEN [c \in Calls |-> IF carried[c] # "none" THEN "none" ELSE journal[c]]
                ELSE journal
  /\ t2' = "persisted"
  /\ UNCHANGED <<life, lease, ownerLeaseLapsed, sleeps, restarts2, rows, carried>>
  /\ UNCHANGED turnVars /\ UNCHANGED lateLanded

Cleanup2 ==
  /\ life.p2 = "alive" /\ t2 = "persisted"
  /\ journal' = [c \in Calls |-> IF carried[c] # "none" THEN "none" ELSE journal[c]]
  /\ carried' = [c \in Calls |-> "none"]
  /\ lease' = [holder |-> "none", expired |-> FALSE]
  /\ t2' = "idle"
  /\ UNCHANGED <<life, ownerLeaseLapsed, sleeps, restarts2, rows, lateOut>>
  /\ UNCHANGED turnVars /\ UNCHANGED lateLanded

Next ==
  \/ \E c \in Calls : Stage(c) \/ Dispatch(c) \/ AbortedDispatch(c)
  \/ \E c \in Calls, out \in {"result", "threw", "timeout_sent"} : Settle(c, out)
  \/ Stop \/ GraceElapses \/ TurnEnds \/ TurnReleases \/ Renew1
  \/ Sleep \/ Wake \/ Kill1 \/ WallClockPassesLease
  \/ Start2 \/ Restart2 \/ Load2 \/ Persist2 \/ Cleanup2

Fairness ==
  /\ WF_vars(GraceElapses) /\ WF_vars(TurnEnds) /\ WF_vars(TurnReleases)
  /\ WF_vars(WallClockPassesLease)
  /\ WF_vars(Start2) /\ WF_vars(Load2) /\ WF_vars(Persist2) /\ WF_vars(Cleanup2)

Spec == Init /\ [][Next]_vars /\ Fairness

NoInterruptedWhileLive == \A c \in Calls : Interrupted(c) => ~CanStillSettle(c)
NeverSettledAndInterrupted == \A c \in Calls : ~(SettledOutcome(c) /\ Interrupted(c))
AtMostOneTerminal == \A c \in Calls : TerminalCount(c) <= 1
NeverRanSaysNeverRan ==
  \A c \in Calls : stage[c] \in {"staged", "aborted"} /\ rows[c] # <<>> => rows[c] = <<"never_ran">>
NoDroppedCall ==
  t1 \in {"saved", "released"} => \A c \in Calls : stage[c] # "none" => rows[c] # <<>>
TimedOutInputSaysMayHaveRun ==
  \A c \in InputCalls : handler[c] = "timeout_sent" => "settled" \notin Range(rows[c])

DeadOwnerGetsRow ==
  \A c \in Inline :
    (life.p1 = "dead" /\ handler[c] # "idle") ~> (rows[c] # <<>> /\ HasTerminal(c))
LateResultRecorded ==
  \A c \in Inline :
    lateLanded[c] ~> ("finished_late" \in Range(lateOut[c]) \/ "settled" \in Range(rows[c]))
====
