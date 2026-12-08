---- MODULE CapitalArm ----
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS StdioSessions, YoloSessions, HttpSessions, Budgets, MaxArms, CallsPerSession,
          MaxDisarms, SyncGate, SessionFilter, YoloDoor, ApprovalAfterGate

VARIABLES arms, calls, disarms

vars == <<arms, calls, disarms>>

Sessions == StdioSessions \cup YoloSessions \cup HttpSessions
ArmSessions == StdioSessions \cup YoloSessions
Spent == {"spent", "ran", "lost"}

Live(j) == arms[j].live /\ ~arms[j].revoked /\ arms[j].used < arms[j].max
Spendable(s) == {j \in DOMAIN arms : Live(j) /\ (SessionFilter => arms[j].session = s)}
Newest(S) == CHOOSE j \in S : \A k \in S : k <= j
Slots == Sessions \X (1..CallsPerSession)

Init == arms = <<>> /\ calls = [c \in Slots |-> [session |-> c[1], phase |-> "idle", arm |-> 0]] /\ disarms = 0

Arm(s, b) ==
  /\ Len(arms) < MaxArms
  /\ arms' = Append(arms, [session |-> s, max |-> b, used |-> 0, revoked |-> FALSE, live |-> TRUE])
  /\ UNCHANGED <<calls, disarms>>

Disarm ==
  /\ disarms < MaxDisarms
  /\ disarms' = disarms + 1
  /\ arms' = [j \in DOMAIN arms |-> IF arms[j].live THEN [arms[j] EXCEPT !.revoked = TRUE] ELSE arms[j]]
  /\ UNCHANGED calls

Expire(j) ==
  /\ arms[j].live
  /\ arms' = [arms EXCEPT ![j].live = FALSE]
  /\ UNCHANGED <<calls, disarms>>

StartCall(c) ==
  /\ calls[c].phase = "idle"
  /\ calls' = [calls EXCEPT ![c].phase = "new"]
  /\ UNCHANGED <<arms, disarms>>

DoorsPass(s) == s \in ArmSessions /\ ~(YoloDoor /\ s \in YoloSessions)

Refuse(c) == calls' = [calls EXCEPT ![c].phase = "refused"] /\ UNCHANGED arms

Gate(c) ==
  /\ SyncGate /\ calls[c].phase = "new"
  /\ LET s == calls[c].session IN
       IF DoorsPass(s) /\ Spendable(s) # {}
       THEN LET j == Newest(Spendable(s)) IN
            /\ arms' = [arms EXCEPT ![j].used = @ + 1]
            /\ calls' = [calls EXCEPT ![c].phase = "spent", ![c].arm = j]
       ELSE Refuse(c)
  /\ UNCHANGED disarms

GateRead(c) ==
  /\ ~SyncGate /\ calls[c].phase = "new"
  /\ LET s == calls[c].session IN
       IF DoorsPass(s) /\ Spendable(s) # {}
       THEN calls' = [calls EXCEPT ![c].phase = "read", ![c].arm = Newest(Spendable(s))] /\ UNCHANGED arms
       ELSE Refuse(c)
  /\ UNCHANGED disarms

GateWrite(c) ==
  /\ calls[c].phase = "read"
  /\ arms' = [arms EXCEPT ![calls[c].arm].used = @ + 1]
  /\ calls' = [calls EXCEPT ![c].phase = "spent"]
  /\ UNCHANGED disarms

Run(c) ==
  /\ calls[c].phase = "spent"
  /\ \/ calls' = [calls EXCEPT ![c].phase = "ran"]
     \/ ApprovalAfterGate /\ calls' = [calls EXCEPT ![c].phase = "lost"]
  /\ UNCHANGED <<arms, disarms>>

Next ==
  \/ \E s \in ArmSessions, b \in Budgets : Arm(s, b)
  \/ Disarm
  \/ \E j \in DOMAIN arms : Expire(j)
  \/ \E c \in Slots : StartCall(c) \/ Gate(c) \/ GateRead(c) \/ GateWrite(c) \/ Run(c)

Spec == Init /\ [][Next]_vars

WithinBudget == \A j \in DOMAIN arms : arms[j].used <= arms[j].max
NoForeignSpend == \A c \in DOMAIN calls : calls[c].phase \in Spent => arms[calls[c].arm].session = calls[c].session
YoloNeverSpends == \A c \in DOMAIN calls : calls[c].session \in YoloSessions => calls[c].phase \notin Spent
RemoteNeverSpends == \A c \in DOMAIN calls : calls[c].session \in HttpSessions => calls[c].phase \notin Spent
EverySpendRuns == \A c \in DOMAIN calls : calls[c].phase # "lost"
====
