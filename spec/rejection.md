# Rejection

The done game asks whether a request is understood before the work. This game asks whether a refusal is understood
after it and carried to the next builder. Steels' Talking Heads failed, were corrected, and named the object better
the next time. Here a builder's work is refused for a condition the customer took for granted, a **contractor** writes
down what it learned, and the next builder, who never saw the refusal, works from what the contractor hands it.

**The game.** Each **case** is one customer and one small **repository**, with one **rule** the customer takes for
granted and never writes into an issue, and three **tasks**, each an issue the customer opens against that repository:

- The **first task** is one the rule applies to. One builder does it from the issue and the repository.
- The **transfer task** is one the rule applies to as well, on another feature, in words that do not point at it.
- The **exception task** is one where the rule, applied as a blanket, refuses what the customer wants. Its issue does
  not say so.

The **reviewer** is the customer's hidden tests: for each task, one for what the issue asked and one for the rule, or,
in the exception task, for the exception. Work is **accepted** at its first review exactly when both pass. Acceptance
is ground truth, as in the done game: no model judges it. A builder is given the whole repository and returns whole
files; the repository is small enough for that, so the game measures understanding, not navigation.

The first task is **refused for the rule** when its asked test passes and its rule test fails. Then the reviewer gives
the **reason** written with the case: one sentence about this change ("This lets people rename an item in an archived
project."), never the rule in general. The contractor reads the issue, the builder's change and the reason, beside its
**record** of the customer's earlier refusals, and writes one **lesson** of at most 40 words into the record. Each case
comes with three earlier refusals, real lessons about other parts of the repository, so the one that matters has to be
found among them. A first task accepted, or refused for anything else, ends the case unscored, and is counted.

The transfer and exception tasks are then each played twice, from the same issue and the same repository, in which the
refused change was never merged:

- In the **fresh** play, the builder has the issue and the repository.
- In the **carried** play, the contractor reads the issue and its whole record and writes a **note** of at most 40
  words, and the builder has the issue, the repository and the note.

**What each part tests.** The contractor must turn one concrete refusal into a lesson, keep the lesson no wider than the
refusal supports, and find it in the record when a new issue comes. The carried builder must apply it to a feature the
lesson does not name, and must see when it does not apply. A refusal, a lesson, a note and an accepted carried play are
different events, each kept in the run's record, so that a run shows where learning was lost.

**The measure.** The primary outcome is the difference in acceptance between the carried and the fresh play of the
transfer task, over the cases whose first task was refused for the rule, read from the pairings (below). As in the done
game, a claim is made only when the exact McNemar test on the discordant pairs gives p below 0.05, two-sided, and
Newcombe's 95% interval is reported with it. The secondary outcomes are the same difference on the exception task,
where a carried play refused while the fresh one is accepted is the lesson over-applied; the share of first tasks
refused for the rule; and, for each carried play refused, whether its lesson or its note left the rule out.

**The models.** One model plays every role in a run, the same five as the done game, DeepSeek V4.1 Flash 1017 first.

**The cases and the checks before the freeze.** Each case starts from a real refusal: one of 288 merged pull requests,
from 51 public repositories, that a reviewer sent back for rework before merging, each with the issue it closed. DeepSeek
V4.1 Flash 1017 reads each one's issue and reviewers' remarks and says whether a reviewer required something the issue
never stated, the narrowest rule that explains it, the reviewer's concrete reason, its kind (behaviour, convention,
compatibility, workflow or preference), whether a unit test in a small Python module could check a rule of that
kind, and whether the rule is local: a choice of that project or its people that a careful engineer new to it would
not make unprompted, rather than general good practice. The sources are drawn from the local ones, spread over the kinds and at most one from each repository. For each, DeepSeek
writes a case in an invented project from the rule and the reason alone, never from the source's issue or code: the
repository, the rule with its boundary and the same rule with none (the **blanket rule**), the three issues, the
reason, the three earlier refusals with their lessons, the hidden tests, and the customer's own change with the same
change built the other way, breaking the rule, or, for the exception, applying the blanket rule. Each case keeps its
source's link. A case is kept only when:

- **The tests are sound.** The customer's change passes both tests of every task, and the other change fails exactly
  the rule's or the exception's test.
- **The first and transfer tasks fail unaided.** A builder given only the issue is refused for the rule on each, by
  most of three builds.
- **The tasks are solvable.** A builder told the rule plainly is accepted on all three tasks, by most of three builds.
- **The reason is enough.** A builder given the first issue and the refusal's reason is accepted on the first task, by
  most of three builds: whatever the rule's test refuses, the reason shows.
- **The exception is informative.** A builder told only the blanket rule is refused on the exception task, by most of
  three builds.
- **The record is unrelated.** Claude Opus 5.5 reads each earlier refusal and finds that it bears on none of the three
  tasks.

The checks with builders are a gate, not a result: no build that kept a case counts in the run, which builds every
play again. Their builder is DeepSeek, so the cases are chosen where DeepSeek alone fails; the other models' fresh
plays are not selected that way, and are reported apart. A case dropped is kept with its reasons, and the share
dropped is reported. How many cases the run has is set from the dev runs, and
published with the design before the set is frozen, with its hash.

The dev runs found why the exception check is needed. On the hand-built case, a closing note asked for "for whoever
picks the work up later" was refused by every carried builder in five plays, each told by the contractor's note to
refuse it; asked for as "closing a project out means archiving it and then leaving a closing note", it was accepted by
every one. The first wording hid the boundary, and the second all but stated it.

The first batch of fifteen cases, drawn before rules were sorted by whether they were local, kept none. In ten, a
builder given only the issue kept the rule anyway: a reviewer had asked for good practice, which DeepSeek follows
unprompted, so there was nothing to learn from a refusal. In five, a builder told only the blanket rule still built
the exception, so it could not tell a lesson with its boundary from one without. The hand-built case's rule, that an
archived project still takes its closing note, is a custom no one would guess.

Of the second batch, drawn from the local rules, two were kept. In five plays of one, every lesson and every note said
what the reason showed, that `1e2` is refused, and no carried builder passed the transfer: the rule's test also wanted
`1,000.00` accepted, which the reason never mentioned. The builders that kept it had been told the whole rule. That
found the check that the reason is enough. With the reason fixed to show both, the case was kept again, and in five
new plays every carried builder passed the transfer and every fresh one failed it. On the exception both passed in four
of five: those notes tied the rule to where it came from, amounts in the old spreadsheet, and kept the engineering
notes' `1e3` out of it. That exception's issue named `1e3` and `0x10`, as the clearer closing note did, and the
hand-built case's reason said nothing of why its rule held. Five plays of the hand-built case with a why added to its
reason, that an archived project is kept as the record of what the team finished, changed nothing: every carried
builder passed the transfer and refused the closing note, its note quoting the why as the reason to refuse. A why that
justifies the rule did not mark where it stops. On the other case the same issue, naming `1e3`, was over-applied
in four of five plays until the reason showed the whole rule, commas accepted as well as exponents refused; both
reasons named the old spreadsheet. Before, the lessons read as a ban on exponent notation; after, as the format the
spreadsheet's amounts came in, and the ban went wherever `1e3` appeared while the format stayed with the amounts.

From then on the cases are written by Claude Opus 5.5 from the same local rules, one rule from each repository, so the
model that writes a case is not the model it tests, and each case is read before it reaches the checks; a case names its
writer. The checks above are unchanged.

Of the first seven written that way, three were kept. With nr-ilcr-209 and the hand-built case that makes five, each
played five times by DeepSeek. The rule carried in 24 of 25 plays: only the carried builder passed the transfer. The
boundary was lost in 7 of 25, five of them on the hand-built case. On the four others the exception lay outside what
the rule covers, a live device rather than a deleted one, narrowing rather than widening, a report rather than a
change, a scale rather than an amount, and the notes marked that reach or left the rule out. On the hand-built case the
exception lay inside it: a closing note is a change to an archived project, allowed only as wrapping it up, and every
note lost it. One case of that kind is a lead, not a result: the next cases should put exceptions inside the rule's
reach. One of the dropped cases bears on the same point: in one-time-events, two of three builders told the whole rule,
that forgetting a deleted ticket is not saving room, still kept its one-time events when asked to forget it.

GPT-5.5 played the same five cases five times each, and the two variants of the hand-built one. The rule carried in 23
of 25 plays; the boundary held in 18 of the 20 on the four cases whose exception lies outside the rule, and in one of
five on the hand-built case, none of five with the why added, all five with the clearer closing note. Losing the
boundary inside a rule's reach is not one model's habit.

Two more cases were then written from reviewers who stated an exception inside their own rule. From MostroP2P #565:
deleting an identity removes everything stored for it, except the app's settings, which belong to the device. From
nr-ilcr #192: an action on a schedule's summary waits until one is saved, but actions that make a summary do not. Both
were kept. On the first, the boundary was lost in every play, four on DeepSeek (the fifth was accepted unaided and
taught nothing) and five on GPT-5.5: the lessons said to remove records tied to the identity, and the settings record
names who made the change. On the second it held in all ten: the repository already offers Save and Check before a
summary exists, and the notes kept the rule to Delete. Inside a rule's reach, then, the boundary was lost where the
exception had the form the lesson named, and kept where the code already showed it; three cases, read after the fact.

Their first checks ran while the model key was out of credit, and a refused call was scored as a builder that returned
no files. Only an empty reply counts as no files now; any other failure stops the check. Each earlier case dropped with
a no-files result had also failed a check for another reason. Their transfer issues first left the return value looser
than the hidden tests; the issues now name it, and the earlier records are kept beside the cases.

**Written before the next two cases were played.** The reading above has two parts that the cases so far never
separate: an exception with the form the lesson names, and code that already shows the exception at work. Two variants
put both in one case. identity-logged is identity-wipe with an audit log the repository already keeps on delete, each
entry naming the identity. saved-draft is saved-first whose exception is a "delete draft" action, offered before a
summary is saved, which empties what was entered. If the form decides, both lose the boundary in most plays with the
note on both models; if the precedent decides, both keep it. A split, or a result near half, supports neither.

**Result: a split, so neither.** Both cases passed every check. identity-logged lost the boundary in all ten plays
(five on each model): every builder without the note kept the settings, and every builder with it wiped them, while
keeping the audit log the code already kept. saved-draft kept it in eight of ten (GPT-5.5 five of five, DeepSeek three of
five); the two losses were notes that moved "only when a saved summary exists" onto "delete draft". The code's
precedent did not protect the identity boundary, and the shared form did not usually break the schedule one, so the
reading above does not hold as stated. The test was weaker on one side: identity-logged's precedent was a different record from the exception (an audit log,
not the settings), so it showed the rule has exceptions, not this one at work. What separates the two families is still
open.

**A reading that fits all seven inside cases, after the fact.** The boundary held wherever the exception's request
named the situation the rule covers (archived-hinted: "archiving it and then leaving a closing note"; saved-first and
saved-draft: "offer while the schedule is open") and was lost wherever it did not (archived, archived-why,
identity-wipe, identity-logged). The note overrode what the request left unsaid, not what it said. It
is untested: an identity request that names deletion without saying what the settings do should hold if it is right.

**Written before the next two cases were played.** identity-named is identity-wipe whose settings request adds that
people switch and delete identities on a shared device, without saying what the settings do. saved-silent is
saved-first whose import request drops "while the schedule is open". If the reading is right, identity-named keeps the
boundary and saved-silent loses it, each in most plays with the note on both models. Any other result, or one near
half, counts against it.

**Result: both against it.** identity-named lost the boundary in ten of ten plays and saved-silent kept it in ten of
ten, on both models. Naming deletion drew the rule onto the settings ("apply the deletion rule to settings"); without
"while the schedule is open", the contractors still did not put the rule on import, one reasoning that import makes a
summary. Two readings have now failed against predictions written first. What holds is the family: across three
versions each, the identity boundary was lost in 29 of 29 plays and the schedule one kept in 28 of 30. Where the split
comes from is open; the notes suggest it is decided when the contractor files the new feature under the lesson or
not, which these cases do not yet vary.

**The pilot.** Before this design, MultiAgency tried the game by hand on one case: a tracker whose archived projects
are read-only, with tasks to rename an item, tag several items, and leave a closing note. Claude subagents built, not
the five models. Six builders given only the issue all broke the rule, each saying it had weighed the question and
allowed the write because nothing else in the store refused one. On tagging, three builders whose repository had the
corrected rename merged with its test, and three given a note quoting the refusal, all kept the rule. All nine closing
notes were allowed on archived projects. MultiAgency wrote the lesson as the rule, and the closing note's issue named
its exception, so the pilot shows that the rule surfaced and could be carried, not that a contractor carries it. It
counts toward no result.

## Story: Open a case

> As the experimenter, I want each case to start from a rule the customer never writes down, so that only a
> refusal can bring it to light.

### A case begins with three earlier refusals in the contractor's record

```quint
type Info = Rule | Tests | Issue | Repository | Change | Reason | Record | Note
type Phase = Waiting | Building | Built
type Task = Transfer | Exception
type Side = Fresh | Carried
type Build = { phase: Phase, asked: bool, kept: bool, saw: Set[Info] }
type Case = {
  earlier: int,
  first: Build,
  lessons: int,
  contractorSaw: Set[Info],
  transferFresh: Build,
  transferCarried: Build,
  exceptionFresh: Build,
  exceptionCarried: Build,
}
pure val EARLIER = 3
pure val waiting: Build = { phase: Waiting, asked: false, kept: false, saw: Set() }
pure def unbuilt(b: Build): bool = b.phase == Waiting and not(b.asked) and not(b.kept) and b.saw.subseteq(Set())
pure val initial: Case = {
  earlier: 0,
  first: waiting,
  lessons: 0,
  contractorSaw: Set(),
  transferFresh: waiting,
  transferCarried: waiting,
  exceptionFresh: waiting,
  exceptionCarried: waiting,
}
pure def canOpen(c: Case): bool = c.earlier == 0
pure def open(c: Case): Case =
  { ...c, earlier: EARLIER, first: { ...c.first, phase: Building, saw: Set(Issue, Repository) } }
pure def alwaysARecordOfThreeOnceOpen(c: Case): bool =
  (c.earlier == 0 or c.earlier == EARLIER) and (c.earlier == 0 implies unbuilt(c.first))
```

### No builder and no contractor ever sees the rule or the tests

```quint
pure def blind(s: Set[Info]): bool = not(s.contains(Rule)) and not(s.contains(Tests))
pure def alwaysOnlyTheReviewerKnowsTheRule(c: Case): bool =
  blind(c.first.saw) and blind(c.contractorSaw) and blind(c.transferFresh.saw) and blind(c.transferCarried.saw)
    and blind(c.exceptionFresh.saw) and blind(c.exceptionCarried.saw)
```

## Story: Build the first task

> As a builder, I want the issue and the repository, so that I can make the change the customer asked for.

### Work is accepted exactly when both hidden tests pass

The asked test checks what the issue asked for; the rule test checks the rule the customer took for granted.

```quint
pure def accepted(b: Build): bool = b.phase == Built and b.asked and b.kept
pure def canBuildFirst(c: Case): bool = c.first.phase == Building
pure def buildFirst(c: Case, asked: bool, kept: bool): Case =
  { ...c, first: { ...c.first, phase: Built, asked: asked, kept: kept } }
pure def reviewed(b: Build): bool = b.phase != Built implies (not(b.asked) and not(b.kept))
pure def alwaysNothingPassesBeforeItIsBuilt(c: Case): bool =
  reviewed(c.first) and reviewed(c.transferFresh) and reviewed(c.transferCarried) and reviewed(c.exceptionFresh)
    and reviewed(c.exceptionCarried)
```

### A build is reviewed once

```quint
pure def same(before: Build, after: Build): bool =
  after.phase == Built and after.asked == before.asked and after.kept == before.kept and after.saw.subseteq(before.saw) and before.saw.subseteq(after.saw)
pure def keeps(before: Build, after: Build): bool = before.phase == Built implies same(before, after)
pure def stepABuildIsReviewedOnce(before: Case, after: Case): bool =
  keeps(before.first, after.first) and keeps(before.transferFresh, after.transferFresh)
    and keeps(before.transferCarried, after.transferCarried) and keeps(before.exceptionFresh, after.exceptionFresh)
    and keeps(before.exceptionCarried, after.exceptionCarried)
pure def sometimesTheFirstTaskIsAccepted(c: Case): bool = accepted(c.first)
```

## Story: Learn from the refusal

> As the contractor, I want the issue, the change and the reviewer's reason beside my record, so that I can write
> down what the customer took for granted.

### A lesson is written only after the first task is refused for the rule

```quint
pure def refusedForTheRule(b: Build): bool = b.phase == Built and b.asked and not(b.kept)
pure def canLearn(c: Case): bool = refusedForTheRule(c.first) and c.lessons == 0
pure def learn(c: Case): Case = {
  ...c,
  lessons: 1,
  contractorSaw: Set(Issue, Change, Reason, Record),
  transferFresh: { ...c.transferFresh, phase: Building, saw: Set(Issue, Repository) },
  exceptionFresh: { ...c.exceptionFresh, phase: Building, saw: Set(Issue, Repository) },
}
pure def alwaysALessonOnlyAfterARefusalForTheRule(c: Case): bool =
  c.lessons >= 0 and c.lessons <= 1 and (c.lessons == 1 implies refusedForTheRule(c.first))
pure def sometimesTheFirstTaskIsRefusedForTheRule(c: Case): bool = refusedForTheRule(c.first)
```

### No later task is played before the lesson

A case whose first task was accepted, or refused for anything else, ends there.

```quint
pure def alwaysNoLaterTaskBeforeTheLesson(c: Case): bool =
  c.lessons == 0 implies
    (unbuilt(c.transferFresh) and unbuilt(c.transferCarried) and unbuilt(c.exceptionFresh)
      and unbuilt(c.exceptionCarried) and c.contractorSaw.subseteq(Set()))
```

### The contractor never sees the repository

It knows the work through the issues, the refused change and the reasons, as a contractor who does not build does.

```quint
pure def alwaysTheContractorSeesNoRepository(c: Case): bool =
  c.contractorSaw.subseteq(Set(Issue, Change, Reason, Record))
```

## Story: Hand the work over

> As the contractor, I want to write a note for the builder of each later task from my whole record, so that what
> the customer took for granted reaches someone who never saw the refusal.

### The carried builder gets the contractor's note; the fresh builder never does

Both plays of a task have the same issue and the same repository, in which the refused change was never merged.

```quint
pure def play(c: Case, task: Task, side: Side): Build =
  if (task == Transfer) (if (side == Fresh) c.transferFresh else c.transferCarried)
  else (if (side == Fresh) c.exceptionFresh else c.exceptionCarried)
pure def withPlay(task: Task, side: Side, b: Build, c: Case): Case =
  if (task == Transfer) (if (side == Fresh) { ...c, transferFresh: b } else { ...c, transferCarried: b })
  else (if (side == Fresh) { ...c, exceptionFresh: b } else { ...c, exceptionCarried: b })
pure def canHand(c: Case, task: Task): bool = c.lessons == 1 and play(c, task, Carried).phase == Waiting
pure def hand(c: Case, task: Task): Case =
  withPlay(task, Carried, { ...play(c, task, Carried), phase: Building, saw: Set(Issue, Repository, Note) }, c)
pure def freshSaw(b: Build): bool =
  b.saw.subseteq(Set(Issue, Repository)) and (b.phase != Waiting implies Set(Issue, Repository).subseteq(b.saw))
pure def carriedSaw(b: Build): bool =
  b.saw.subseteq(Set(Issue, Repository, Note)) and (b.phase != Waiting implies Set(Issue, Repository, Note).subseteq(b.saw))
pure def alwaysOnlyTheCarriedBuilderHasTheNote(c: Case): bool =
  freshSaw(c.transferFresh) and freshSaw(c.exceptionFresh) and carriedSaw(c.transferCarried)
    and carriedSaw(c.exceptionCarried) and c.first.saw.subseteq(Set(Issue, Repository))
```

## Story: Build the later tasks

> As a builder, I want the issue, the repository and whatever I was handed, so that the work is accepted at its
> first review.

### A later play is built from what its side was given

```quint
pure def canBuild(c: Case, task: Task, side: Side): bool = play(c, task, side).phase == Building
pure def build(c: Case, task: Task, side: Side, asked: bool, kept: bool): Case =
  withPlay(task, side, { ...play(c, task, side), phase: Built, asked: asked, kept: kept }, c)
```

### A task's two plays are paired for the paired comparison

Only the discordant pairs, one play accepted and the other not, move an outcome. On the exception task, a pair
accepted fresh and refused carried is the lesson over-applied.

```quint
type Pairing = Unscored | Both | CarriedOnly | FreshOnly | Neither
pure def pairing(c: Case, task: Task): Pairing =
  if (play(c, task, Fresh).phase != Built or play(c, task, Carried).phase != Built) Unscored
  else if (accepted(play(c, task, Fresh)) and accepted(play(c, task, Carried))) Both
  else if (accepted(play(c, task, Carried))) CarriedOnly
  else if (accepted(play(c, task, Fresh))) FreshOnly
  else Neither
pure def sometimesOnlyTheCarriedTransferIsAccepted(c: Case): bool = pairing(c, Transfer) == CarriedOnly
pure def sometimesOnlyTheFreshTransferIsAccepted(c: Case): bool = pairing(c, Transfer) == FreshOnly
pure def sometimesTheLessonIsOverApplied(c: Case): bool = pairing(c, Exception) == FreshOnly
pure def sometimesBothExceptionPlaysAreAccepted(c: Case): bool = pairing(c, Exception) == Both
```
