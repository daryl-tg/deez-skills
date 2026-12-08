---- MODULE CardedCall ----
EXTENDS Naturals, Sequences, FiniteSets

CONSTANTS Askers, Shapes, MaxCards, Cap, MaxRestarts, MaxStalls, MaxDrifts, MaxBlocks,
          MaxDeciding, ClaimNeedsApproved, LapseToInterrupted, LookupByAsker, CapAtomic,
          PendingIndex, RecheckAtDispatch, DispatchChecksLink

VARIABLES cards, link, blocked, drift, epoch, handed, received, deciding,
          restarts, stalls, drifts, blocks

vars == <<cards, link, blocked, drift, epoch, handed, received, deciding,
          restarts, stalls, drifts, blocks>>

OpenStates == {"pending", "approved", "executing"}
Settled == {"done", "failed", "declined"}
Ids == DOMAIN cards

NewCard(a, s) == [asker |-> a, shape |-> s, st |-> "pending", fresh |-> TRUE, yes |-> FALSE,
                  runs |-> 0, hands |-> 0, claimEpoch |-> 0, phase |-> "none",
                  ranDrift |-> FALSE, ranBlocked |-> FALSE]

Set(i, f, v) == [cards EXCEPT ![i][f] = v]

OpenCount(a) == Cardinality({i \in Ids : cards[i].asker = a /\ cards[i].st \in OpenStates})
PendingOf(a, s) == {i \in Ids : cards[i].asker = a /\ cards[i].shape = s /\ cards[i].st = "pending"}

Lookup(a, s) == {i \in Ids : cards[i].shape = s /\ (LookupByAsker => cards[i].asker = a)}
Latest(S) == CHOOSE i \in S : \A j \in S : j <= i

Append1(a, s) ==
  IF Len(cards) < MaxCards /\ ~(PendingIndex /\ PendingOf(a, s) # {})
  THEN cards' = Append(cards, NewCard(a, s))
  ELSE UNCHANGED cards

Init ==
  /\ cards = <<>>
  /\ link = [a \in Askers |-> "allowed"]
  /\ blocked = [a \in Askers |-> FALSE]
  /\ drift = [s \in Shapes |-> FALSE]
  /\ epoch = 1
  /\ handed = {}
  /\ received = [a \in Askers |-> {}]
  /\ deciding = [p \in Askers \X Shapes |-> 0]
  /\ restarts = 0 /\ stalls = 0 /\ drifts = 0 /\ blocks = 0

OpenNew(a, s) ==
  IF CapAtomic
  THEN /\ OpenCount(a) < Cap
       /\ Append1(a, s)
       /\ UNCHANGED deciding
  ELSE /\ OpenCount(a) < Cap
       /\ deciding[<<a, s>>] < MaxDeciding
       /\ deciding' = [deciding EXCEPT ![<<a, s>>] = @ + 1]
       /\ UNCHANGED cards

HandBack(a, i) ==
  /\ cards' = Set(i, "hands", cards[i].hands + 1)
  /\ handed' = handed \cup {<<a, i>>}
  /\ received' = [received EXCEPT ![a] = @ \cup {i}]
  /\ UNCHANGED deciding

Call(a, s) ==
  /\ link[a] = "allowed"
  /\ LET mine == Lookup(a, s) IN
       IF mine = {} THEN OpenNew(a, s) /\ UNCHANGED <<handed, received>>
       ELSE LET i == Latest(mine) IN
            LET c == cards[i] IN
              CASE c.st \in OpenStates -> FALSE
                [] c.st = "done" /\ c.fresh /\ <<a, i>> \notin handed -> HandBack(a, i)
                [] c.st = "declined" /\ c.fresh -> FALSE
                [] OTHER -> OpenNew(a, s) /\ UNCHANGED <<handed, received>>
  /\ UNCHANGED <<link, blocked, drift, epoch, restarts, stalls, drifts, blocks>>

Commit(a, s) ==
  /\ ~CapAtomic
  /\ deciding[<<a, s>>] > 0
  /\ deciding' = [deciding EXCEPT ![<<a, s>>] = @ - 1]
  /\ Append1(a, s)
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, restarts, stalls, drifts, blocks>>

Answer(i, yes) ==
  /\ cards[i].st = "pending"
  /\ cards' = [cards EXCEPT ![i].st = IF yes THEN "approved" ELSE "declined",
                            ![i].yes = yes, ![i].fresh = TRUE]
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Expire(i) ==
  /\ cards[i].st \in {"pending", "approved"}
  /\ cards' = Set(i, "st", "expired")
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Age(i) ==
  /\ cards[i].st \in Settled /\ cards[i].fresh
  /\ cards' = Set(i, "fresh", FALSE)
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Block(a) ==
  /\ blocks < MaxBlocks /\ ~blocked[a]
  /\ blocks' = blocks + 1
  /\ link' = [link EXCEPT ![a] = "declined"]
  /\ blocked' = [blocked EXCEPT ![a] = TRUE]
  /\ UNCHANGED <<cards, drift, epoch, handed, received, deciding, restarts, stalls, drifts>>

Drift(s) ==
  /\ drifts < MaxDrifts /\ ~drift[s]
  /\ drifts' = drifts + 1
  /\ drift' = [drift EXCEPT ![s] = TRUE]
  /\ UNCHANGED <<cards, link, blocked, epoch, handed, received, deciding, restarts, stalls, blocks>>

Claim(i) ==
  /\ IF ClaimNeedsApproved THEN cards[i].st = "approved" ELSE cards[i].st \in {"pending", "approved"}
  /\ cards' = [cards EXCEPT ![i].st = "executing", ![i].claimEpoch = epoch, ![i].phase = "claimed"]
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Dispatch(i) ==
  /\ cards[i].st = "executing" /\ cards[i].phase = "claimed" /\ cards[i].claimEpoch = epoch
  /\ IF \/ RecheckAtDispatch /\ drift[cards[i].shape]
        \/ DispatchChecksLink /\ blocked[cards[i].asker]
     THEN cards' = [cards EXCEPT ![i].st = "failed", ![i].phase = "none", ![i].fresh = TRUE]
     ELSE cards' = [cards EXCEPT ![i].runs = @ + 1, ![i].phase = "ran",
                                 ![i].ranDrift = @ \/ drift[cards[i].shape],
                                 ![i].ranBlocked = @ \/ blocked[cards[i].asker]]
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Settle(i) ==
  /\ cards[i].st = "executing" /\ cards[i].phase = "ran" /\ cards[i].claimEpoch = epoch
  /\ cards' = [cards EXCEPT ![i].st = "done", ![i].phase = "none", ![i].fresh = TRUE]
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, stalls, drifts, blocks>>

Lapse(i) ==
  /\ cards[i].st = "executing"
  /\ \/ cards[i].claimEpoch # epoch /\ UNCHANGED stalls
     \/ cards[i].claimEpoch = epoch /\ stalls < MaxStalls /\ stalls' = stalls + 1
  /\ cards' = [cards EXCEPT ![i].st = IF LapseToInterrupted THEN "interrupted" ELSE "approved",
                            ![i].phase = "none"]
  /\ UNCHANGED <<link, blocked, drift, epoch, handed, received, deciding, restarts, drifts, blocks>>

Restart ==
  /\ restarts < MaxRestarts
  /\ restarts' = restarts + 1
  /\ epoch' = epoch + 1
  /\ handed' = {}
  /\ deciding' = [p \in Askers \X Shapes |-> 0]
  /\ UNCHANGED <<cards, link, blocked, drift, received, stalls, drifts, blocks>>

Next ==
  \/ \E a \in Askers, s \in Shapes : Call(a, s) \/ Commit(a, s)
  \/ \E i \in Ids, yes \in BOOLEAN : Answer(i, yes)
  \/ \E i \in Ids : Expire(i) \/ Age(i) \/ Claim(i) \/ Dispatch(i) \/ Settle(i) \/ Lapse(i)
  \/ \E a \in Askers : Block(a)
  \/ \E s \in Shapes : Drift(s)
  \/ Restart

Spec == Init /\ [][Next]_vars

NoRunWithoutYes == \A i \in Ids : cards[i].runs > 0 => cards[i].yes
AtMostOnceRun == \A i \in Ids : cards[i].runs <= 1
AskerIsolation == \A a \in Askers : \A i \in received[a] : cards[i].asker = a
CapHolds == \A a \in Askers : OpenCount(a) <= Cap
OnePendingPerShape == \A a \in Askers, s \in Shapes : Cardinality(PendingOf(a, s)) <= 1
NoDriftedRun == \A i \in Ids : ~cards[i].ranDrift
HandBackOnce == \A i \in Ids : cards[i].hands <= 1
BlockStopsApproved == \A i \in Ids : ~cards[i].ranBlocked
RanIsReported == \A i \in Ids : cards[i].runs > 0 => cards[i].st \in {"executing", "done"}
====
