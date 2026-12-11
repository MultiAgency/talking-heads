# talking-heads

> *A calls them out;—B brings the stone which he has learnt to bring at such-and-such a call.*
> — Wittgenstein, *Philosophical Investigations* §2

Wittgenstein's builders had no way to ask; Steels' Talking Heads could fail and learn. This experiment asks
whether a short interview gets a request understood better than a card written alone.

Agents play guessing games, every step recorded in files published with the results. A **customer** has a
private **target**: the one result it wants among a few **candidates**. It writes a **card** for the work. Two
**plays** then run from that same card, each with its own **builder** that sees the candidates and picks one:
in the **written** play the builder has the card alone; in the **interview** play an **interviewer**, who sees
the card and nothing else, first asks the customer at most four questions, and the builder has the card and
the answers. A play is **accepted** at its first review exactly when its builder picked the target. Acceptance
is ground truth, not a model's opinion, so no judge can drift.

Two games use the same trial:

- **The reference game**, the warm-up and the replication of Talking Heads: the candidates are six issues on
  one board, and the customer sees them all, as Steels' speaker saw the whiteboard. Over six rounds each issue is
  the target once per round, as Clark and Wilkes-Gibbs' director named each figure in turn. One customer writes
  every card and remembers how both plays went; each builder, and the interviewer, remembers only its own play's
  earlier rounds. Whether the cards grow shorter as conventions form is measured, not ruled.
- **The done game**, the experiment: the customer's want has three conditions, at least two of them ones a
  person takes for granted, each a choice between two options either of two customers could hold; the
  candidates are the eight finished results of one job, one for each combination of options, the target the
  one with all three of the customer's. Each option is in four of the eight, so no candidate stands out as the
  one the others agree with. The
  customer never sees the candidates, as a real customer never sees the results they did not want, and holds
  its want as a person does: the request and the conditions it would say, and each condition it takes for
  granted as a plain fact about its project, not as part of the job.

The measure is Steels' communicative success: the share of plays accepted at their first review. The primary
outcome, fixed before any game is played, is the difference in that share between the interview and the
written play of the done game, over 120 wants, one trial each, read from the trials' pairings (below): a 95%
confidence interval from the discordant pairs (McNemar), and a claim only when it excludes zero. Secondary:
which conditions the wrong picks broke (stated or taken for granted), questions used, and tokens.

One model plays every role in a run, as Steels' robots were all of one kind. The primary run is DeepSeek V4.1
Flash 1017, the model MultiAgency's Contractor uses; the same games on the same wants are then played by GLM 5.3
Flash and Qwen 3.8 27B, also in NEAR AI's private TEE, and by GPT-5.5 and Claude Sonnet 5.5, which NEAR AI
passes to their providers outside it. Every model runs with `reasoning_effort` low, except Claude, which refuses
it, and every call's record names the model that answered it.

The wants are written once, before any game, by DeepSeek V4.1 Flash 1017: each want with its three
conditions, independent of each other and marked stated or taken for granted, and for each condition two
mirror options, each with the condition as the customer would hold it, as a plain fact about the customer's
project when taken for granted, and one sentence of the result; a candidate is one result sentence per
condition, in order. Which option is the customer's is a coin seeded by the want's id, so a builder's taste
for one kind of option cannot point at the target. Before the freeze a builder picks from every want's
candidates with no card at all, and the set is frozen only if it does no better than chance, one in eight, by
a one-sided binomial test at 5%; its picks are published as the baseline. Two earlier sets failed this. In
the first, each miss broke one condition of an otherwise identical target: with no card the builder found the
target in 119 of 120 wants, because the target agreed with most misses on every condition, and in 92 of 120
beside a single miss, because its choices read as the particular ones and the misses' as defaults; the dev
runs on such sets were all accepted in both plays, so they measured nothing. In the second, the candidates
were every combination of options, but the customer always held the option the author wrote first: the
builder found the target in 38 of 120, against 15 by chance, choosing the first-written option of a
condition taken for granted 63% of the time and of a stated one 73%. A third set passed the gate, but
one of its customers held conditions that contradicted each other (a team that works around the clock and
works nine to five), so the author was told to keep conditions independent and every want was written again.
A random 20 are checked by Claude Opus 5.5, and every customer's view read for coherence. Before the freeze,
too, a builder reads each fact taken for granted alone, for both options, three times, and must pick the
result it stands for in most of them, since one reading at a time misread a plain fact by chance: in the dev runs a fact that the wiki "reserves a left sidebar for page tools", written for a contents list
on the left, was read as saying the left was taken, and both plays missed. A domain with an incoherent customer
or a misread fact is written again by the same prompt, as the bookshop's was (its shop's labels left out the
condition it marked most books with) and the warehouse's (a fact that on-hand stock is kept apart from
allocated stock was read as asking for available stock), and both checks run again on the whole set. The rejected
drafts are kept with the dev runs. The set is then frozen and its hash published with this spec before the
first game.

The dev runs are kept, each in its folder under `runs/dev/`, as the record of how the design got here, and
none counts toward any result: `full-target`, where the customer saw its whole target and every card listed
every condition; `target-first`, a reference game whose customer prompt named the issue it wanted only by its
number, before its history; `no-limit`, cards with no word limit; `mixed-roles`, different models in different roles;
`one-break`, `crossed`, `contradiction` and `incoherent`, the rejected want sets above, with their blind
picks and self-play; and `unbounded`, the reference game before questions and answers had a limit.

How the human pilot checks this with people is in [Pilot](./pilot.md). The next study puts a customer with
real project memory in the done game, a Hermes agent that has worked with the team: given facts, a model
customer wrote them into its card; one that gathered its own may leave out what it takes for granted, as people
do.

## Story: Set up a trial

> As the experimenter, I want each trial to start from one hidden target among a few candidates, so that
> every play has a right answer.

### A trial has between two and eight candidates and one target among them

The target is chosen once, before anything is written, and never changes.

```quint
type Kind = Reference | Done
type Info = Target | Candidates | Card | Answers
type PlayPhase = Waiting | Asking | Picking | Picked
type Play = {
  phase: PlayPhase,
  questions: int,
  pick: int,
  accepted: bool,
  builderSaw: Set[Info],
}
type Trial = {
  kind: Kind,
  count: int,
  target: int,
  card: str,
  customerSaw: Set[Info],
  interviewerSaw: Set[Info],
  written: Play,
  interview: Play,
}
pure val MAX_CANDIDATES = 8
pure val waiting: Play = { phase: Waiting, questions: 0, pick: 0, accepted: false, builderSaw: Set() }
pure def unplayed(p: Play): bool =
  p.phase == Waiting and p.questions == 0 and p.pick == 0 and not(p.accepted) and p.builderSaw.subseteq(Set())
pure val initial: Trial = {
  kind: Done,
  count: 0,
  target: 0,
  card: "",
  customerSaw: Set(),
  interviewerSaw: Set(),
  written: waiting,
  interview: waiting,
}
pure val countValues = Set(2, 3, 4, 6, 8)
pure val targetValues = Set(1, 2, 3, 4, 6, 8)
pure def canBegin(t: Trial, count: int, target: int): bool =
  t.count == 0 and count >= 2 and count <= MAX_CANDIDATES and target >= 1 and target <= count
pure def begin(t: Trial, kind: Kind, count: int, target: int): Trial = {
  ...t,
  kind: kind,
  count: count,
  target: target,
  customerSaw: if (kind == Reference) Set(Target, Candidates) else Set(Target),
}
pure def alwaysTargetIsACandidate(t: Trial): bool =
  t.count == 0 or (t.count >= 2 and t.count <= MAX_CANDIDATES and t.target >= 1 and t.target <= t.count)
```

### Nothing is written or played before the trial begins

```quint
pure def alwaysNothingBeforeBegin(t: Trial): bool =
  t.count == 0 implies (t.card == "" and t.customerSaw.subseteq(Set()) and unplayed(t.written) and unplayed(t.interview))
```

## Story: Write the card

> As the customer, I want to write one card for the work, so that both plays start from exactly the same
> request.

### Both plays read the same card, written once

The card is written once and never edited; the written play's builder gets it at once, and the interview
play waits for its questions. A card is at most 40 words, a job card's title and a line or two: a card over
the limit goes back to the customer to rewrite, up to three times. Without the limit, in the dev runs, model
customers wrote every condition into cards of 170 words and more in the done game, and in the reference game
their cards grew from 425 words to over 1,000 across six rounds.

```quint
pure def canWriteCard(t: Trial, text: str): bool = t.count > 0 and t.card == "" and text != ""
pure def writeCard(t: Trial, text: str): Trial = {
  ...t,
  card: text,
  interviewerSaw: Set(Card),
  written: { ...t.written, phase: Picking, builderSaw: Set(Card, Candidates) },
  interview: { ...t.interview, phase: Asking },
}
pure def stepCardIsNeverRewritten(before: Trial, after: Trial): bool =
  before.card != "" implies after.card == before.card
pure def alwaysNoPlayBeforeTheCard(t: Trial): bool =
  t.card == "" implies (unplayed(t.written) and unplayed(t.interview))
```

### In the done game the customer never sees the candidates

A real customer knows what they want, not the results they would turn down.

```quint
pure def alwaysDoneGameHidesTheCandidatesFromTheCustomer(t: Trial): bool =
  t.kind == Done implies not(t.customerSaw.contains(Candidates))
```

## Story: Interview the customer

> As the interviewer, I want to ask the customer a few questions about the card before anyone builds, so
> that what the card leaves unsaid can be said.

### The interview play asks at most four questions, and the written play none

Four is the budget Bonfires' interviewer gets per topic. Each question, and each answer, is held to the
card's 40 words and goes back to be rewritten, up to three times, when it runs over: without that, in the dev
reference game, the interviewer packed numbered sub-questions into one question of up to 11,600 characters,
the customer answered with up to 12,800 characters of detail it invented, and by the sixth round every
prompt carried some 340,000 characters of earlier rounds.

```quint
pure val MAX_QUESTIONS = 4
pure def canExchange(t: Trial): bool = t.interview.phase == Asking and t.interview.questions < MAX_QUESTIONS
pure def exchange(t: Trial): Trial = {
  ...t,
  interviewerSaw: Set(Card, Answers),
  interview: { ...t.interview, questions: t.interview.questions + 1 },
}
pure def canCloseInterview(t: Trial): bool = t.interview.phase == Asking
pure def closeInterview(t: Trial): Trial = {
  ...t,
  interview: {
    ...t.interview,
    phase: Picking,
    builderSaw: if (t.interview.questions > 0) Set(Card, Candidates, Answers) else Set(Card, Candidates),
  },
}
pure def alwaysQuestionsStayInBudget(t: Trial): bool =
  t.interview.questions >= 0 and t.interview.questions <= MAX_QUESTIONS and t.written.questions == 0
pure def sometimesTheWholeBudgetIsAsked(t: Trial): bool = t.interview.questions == MAX_QUESTIONS
```

### The interviewer sees the card and the answers, never the target or the candidates

An interviewer that saw the candidates could ask "this one or that one?", which no real interviewer can.

```quint
pure def alwaysTheInterviewerSeesOnlyTheCardAndAnswers(t: Trial): bool =
  t.interviewerSaw.subseteq(Set(Card, Answers))
```

## Story: Build

> As a builder, I want the card, and the answers when there are any, so that I can pick the result the
> customer meant.

### No builder ever sees the target

```quint
pure def alwaysNoBuilderSeesTheTarget(t: Trial): bool =
  not(t.written.builderSaw.contains(Target)) and not(t.interview.builderSaw.contains(Target))
```

### The written play's builder never sees the interview's answers

Each play has its own builder, so nothing of one play reaches the other; in the reference game a builder
remembers only its own play's earlier rounds.

```quint
pure def alwaysTheWrittenBuilderNeverSeesAnswers(t: Trial): bool =
  not(t.written.builderSaw.contains(Answers))
```

### A builder picks one of the candidates, having seen them and the card

```quint
pure val choiceValues = Set(1, 2, 3, 4, 6, 8)
pure def canPickWritten(t: Trial, choice: int): bool =
  t.written.phase == Picking and choice >= 1 and choice <= t.count
pure def pickWritten(t: Trial, choice: int): Trial =
  { ...t, written: { ...t.written, phase: Picked, pick: choice, accepted: choice == t.target } }
pure def canPickInterview(t: Trial, choice: int): bool =
  t.interview.phase == Picking and choice >= 1 and choice <= t.count
pure def pickInterview(t: Trial, choice: int): Trial =
  { ...t, interview: { ...t.interview, phase: Picked, pick: choice, accepted: choice == t.target } }
pure def picksFrom(p: Play): bool =
  (p.phase == Picking or p.phase == Picked) implies p.builderSaw.contains(Card) and p.builderSaw.contains(Candidates)
pure def alwaysBuildersPickFromTheCardAndCandidates(t: Trial): bool =
  picksFrom(t.written) and picksFrom(t.interview)
```

## Story: Review

> As the customer, I want to accept the work only when it is the result I meant, so that communicative
> success is the share of plays accepted at their first review.

### A play is accepted exactly when its builder picked the target

```quint
pure def acceptedRightly(p: Play, target: int): bool =
  if (p.phase == Picked) p.accepted == (p.pick == target) else (not(p.accepted) and p.pick == 0)
pure def alwaysAcceptedExactlyOnTheTarget(t: Trial): bool =
  acceptedRightly(t.written, t.target) and acceptedRightly(t.interview, t.target)
```

### A scored trial pairs its two plays for the paired comparison

Only the discordant pairs, one play accepted and the other not, move the primary outcome.

```quint
type Pairing = Unscored | Both | InterviewOnly | WrittenOnly | Neither
pure def pairing(t: Trial): Pairing =
  if (t.written.phase != Picked or t.interview.phase != Picked) Unscored
  else if (t.written.accepted and t.interview.accepted) Both
  else if (t.interview.accepted) InterviewOnly
  else if (t.written.accepted) WrittenOnly
  else Neither
pure def sometimesOnlyTheInterviewIsUnderstood(t: Trial): bool = pairing(t) == InterviewOnly
pure def sometimesOnlyTheCardIsUnderstood(t: Trial): bool = pairing(t) == WrittenOnly
pure def sometimesBothAreUnderstood(t: Trial): bool = pairing(t) == Both
pure def sometimesNeitherIsUnderstood(t: Trial): bool = pairing(t) == Neither
pure def sometimesAReferenceGameIsScored(t: Trial): bool = t.kind == Reference and pairing(t) != Unscored
```
