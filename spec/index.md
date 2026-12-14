# talking-heads

> *A calls them out;—B brings the stone which he has learnt to bring at such-and-such a call.*
> — Wittgenstein, *Philosophical Investigations* §2

Wittgenstein's builders had no way to ask; Steels' Talking Heads could fail and learn. This experiment asks whether
a short interview gets a request understood better than a card written alone, and, in its third game, whether a
refusal is understood and carried to a builder who never saw it.

**How to read this.** The game in brief, then the result and its table. Then the design: the games, the measure,
the models, the wants and the checks they passed. Then the full results, and the sets and runs that were rejected on
the way. The stories after that are the rules every trial keeps, each with its Quint model, which `pnpm check`
verifies. Every call of every trial, prompt and reply, is in `runs/main/`, one folder per model.

**The game.** Agents play guessing games, and every step is recorded in files published with the results. A
**customer** has a private **target**: the one result it wants among a few **candidates**. It writes a **card** for
the work. Two **plays** then run from that same card, each with its own **builder**, which sees the candidates and
picks one. In the **written** play, the builder has the card alone. In the **interview** play, an **interviewer**
first asks the customer at most four questions; it sees the card and nothing else. The builder then has the card and
the answers. A play is **accepted** at its first review exactly when its builder picked the target. Acceptance is
ground truth, not a model's opinion, so no judge can drift.

**Result.** Over 120 frozen wants, the interview helped every model tried, but not by enough to claim it. In the
primary run, the written play was accepted 89 times and the interview play 96 (p = 0.09, by the rule fixed when the
wants were frozen; the looser rule this spec first held would have claimed it). Nearly every wrong pick broke a
condition the customer took for granted, not one it said, and the interview recovered some of those. The run was too
small to settle the question: at the rates seen, it had about a 40% chance of detecting a difference this size, and
about 270 wants would give 80%. The reference game measured nothing, since every play of every model succeeded. The
full results follow the account of the freeze below.

| Model | Written | Interview | Interview only | Card only | Exact McNemar p |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash 1017 (primary) | 89 | 96 | 10 | 3 | 0.092 |
| GLM 5.3 Flash | 92 | 99 | 13 | 6 | 0.167 |
| Qwen 3.8 27B | 84 | 93 | 17 | 8 | 0.108 |
| GPT-5.5 | 100 | 104 | 4 | 0 | 0.125 |
| Claude Sonnet 5.5 | 101 | 108 | 8 | 1 | 0.039 |

Plays accepted in the done game, of 120 wants each. "Interview only" and "Card only" count the trials accepted in
one play and not the other; only these move the outcome.

**The games.** The first two use the same trial; the third has its own, in [Rejection](./rejection.md).

- **The reference game** is the warm-up and the replication of Talking Heads. The candidates are six issues on one
  board, and the customer sees them all, as Steels' speaker saw the whiteboard. Over six rounds, each issue is the
  target once per round, as Clark and Wilkes-Gibbs' director named each figure in turn. One customer writes every
  card and remembers how both plays went. Each builder, and the interviewer, remembers only its own play's earlier
  rounds. Whether the cards grow shorter as conventions form is measured, not ruled.
- **The done game** is the experiment. The customer's want has three conditions, and at least two of them are ones a
  person takes for granted. Each condition is a choice between two options, either of which a customer could hold.
  The candidates are the eight finished results of one job, one for each combination of options, and the target is
  the one with all three of the customer's. Each option is in four of the eight, so no candidate stands out as the
  one the others agree with. The customer never sees the candidates, as a real customer never sees the results they
  did not want. It holds its want as a person does: the request, the conditions it would say, and ten or eleven
  plain facts about its project, in no telling order. Two or three of those facts are the conditions it takes for
  granted; the other eight decide nothing. A card of 40 words cannot carry them all, so the customer must judge
  which matter, as a person does.
- **The rejection game** is the repeated game the other two lack. A builder's change to a small repository is
  refused by the customer's hidden tests for a rule the customer took for granted; a contractor writes down what it
  learned; and on two later tasks, one the rule applies to and one it does not, a builder given the contractor's
  note is compared with one given only the issue. It has not been played yet.

**The measure.** The measure is Steels' communicative success: the share of plays accepted at their first review.
The primary outcome was fixed before any game on the frozen wants. It is the difference in that share between the
interview and the written play of the done game, over 120 wants with one trial each, read from the trials' pairings
(below). A claim is made only when the exact McNemar test on the discordant pairs gives p below 0.05, two-sided, and
Newcombe's 95% interval for the paired difference is reported with it. The secondary outcomes are which conditions
the wrong picks broke (stated or taken for granted), the questions used, and tokens.

The first version of this spec used a different rule. It claimed when a simple 95% interval from the discordant
pairs, the difference plus or minus 1.96 times its standard error, excluded zero. That interval is too narrow when
discordant pairs are few, so the exact test replaced it. The change came with the buried facts, before the wants
were frozen and before any game was played on them.

**The models.** One model plays every role in a run, as Steels' robots were all of one kind. The primary run is
DeepSeek V4.1 Flash 1017, the model MultiAgency's Contractor uses. The same games on the same wants are then played
by four secondary models: GLM 5.3 Flash and Qwen 3.8 27B, also in NEAR AI's private TEE, and GPT-5.5 and Claude
Sonnet 5.5, which NEAR AI passes to their providers outside it. Every model runs with `reasoning_effort` low, except
Claude, which refuses it. Every call's record names the model that answered it.

**The wants.** DeepSeek V4.1 Flash 1017 wrote the wants once, before any game. Each want has three conditions,
independent of each other, each marked stated or taken for granted. Each condition has two mirror options. An option
gives the condition as the customer would hold it, as a plain fact about the customer's project when the condition
is taken for granted, and one sentence of the result. Each want also has eight background facts about the same
project, as particular and as likely to seem to matter, that bear on none of the conditions. A candidate is one
result sentence per condition, in order. Which option is the customer's is decided by a coin seeded by the want's
id, so a builder's taste for one kind of option cannot point at the target.

**The checks before the freeze.** A DeepSeek builder runs three checks:

- **Blind pick.** With no card at all, it picks from every want's candidates. The set is frozen only if it does no
  better than chance, one in eight, by a one-sided binomial test at 5%. Its picks are published as the baseline.
- **Fact check.** It reads each fact taken for granted alone, for both options, and must pick the result the fact
  stands for.
- **Background check.** It reads each background fact alone and must find that it decides none of the three choices.

Each fact is read three times and judged by the majority, since a single reading misread a plain fact by chance.
Claude Opus 5.5 checks a random 20 wants and reads every customer's view for coherence. A want with an incoherent
customer or a fact that fails is written again by the same prompt, which is told the other wants of its domain so
that the new one differs from them. Every check then runs on it again, until every want passes. Each check judges
one want at a time; the blind pick's test against chance is taken over the whole set at the freeze. The wants
written over are kept with the dev runs. The set's hash was written to `wants/frozen.json` before the first game,
and every game checks the wants and the board against it.

**The frozen set.** The hash was first published with the results below, not before them. The set was frozen as
sha256 `b5a21616c8c0f48b5ae96a1d7300654b8735fba5f125bd20ce15de3c3308c1d4`, with the board
`939ae8812ba7dd02e75cb81224a6ac0d3bb431a4bcce9ecef34a812dd706da96`. With no card, the builder found the target in 18
of 120 wants, against 15 by chance (p = 0.24). After the results, the background check was found to count a reply it
could not read as deciding none. Every background fact was read again with that fixed, three times each, into
`runs/main/deepseek/background-reread.jsonl`. No reply was unreadable, but 2 of the 960 facts were now read as
deciding a choice by most reads, though the first reading had passed them: w8-2's "Rooms are managed in a separate
facilities database" (how rooms are referred to) and w16-1's "Your reception team reviews the next day's schedule
each afternoon" (when reminders go out). The frozen set is kept as it was. Every model accepted w16-1 in both plays.
GLM and Sonnet accepted w8-2 only with the interview; without it, Sonnet's 8 against 1 would be 7 against 1, p =
0.070.

**The full results.**

- **The primary run.** DeepSeek's written play was accepted in 89 of 120 trials and its interview play in 96. 10
  trials were accepted only with the interview and 3 only with the card: a difference of 5.8 points (95% interval
  −0.2 to 12.1), with exact McNemar p = 0.092, so no claim is made. The first version's interval, 0.04 to 11.6
  points, would have excluded zero, as it would have for GPT-5.5 and Sonnet.
- **Power.** With 10 trials of 120 won only by the interview and 3 only by the card, an exact McNemar test at 5%
  detects a difference this size about 40% of the time. About 270 wants would detect it 80% of the time.
- **The other models** leaned the same way (see the table above). Only Sonnet's p is below 0.05; it is one of four
  secondary runs, no claim rests on it, and it falls above 0.05 without w8-2 (see the frozen set).
- **What the misses broke.** Every wrong pick broke only conditions the customer took for granted, except one of
  GPT-5.5's interview picks, which broke a stated one. The interview broke fewer of them in every model: 27 against
  the card's 32 for DeepSeek, 23 against 29 for GLM, 32 against 43 for Qwen, 17 against 20 for GPT-5.5, and 13
  against 19 for Sonnet.
- **Card length.** The models that wrote longer cards, GPT-5.5 at 36.8 words and Sonnet at 37.9 against DeepSeek's
  30.3, missed less with the card alone and left the interview less to find.
- **Questions and tokens.** Interviewers asked nearly all four questions, 3.8 to 4.0 a trial. A trial took from
  4,600 tokens (GPT-5.5) to 12,600 (Sonnet), and 6,300 for DeepSeek.
- **The reference game.** Every play of every model was accepted, in all 36 trials: on a board of six issues the
  customer could name, the interview had nothing to add. The cards did not grow shorter over the six rounds;
  DeepSeek's averaged 24.8 words in the first round and 31.2 in the last, and Sonnet's 38.3 and 38.7.
- **Trials played again.** Four trials were played again from the start. GLM's w19-1 and w22-3 and Sonnet's 14th
  reference trial were played again after the customer wrote nothing within 40 words in three attempts. Qwen's 33rd
  reference trial was played again after NEAR AI timed out five times on one call.

**The rejected sets.** Four earlier want sets were rejected:

1. **`one-break`.** Each miss broke one condition of an otherwise identical target. With no card, the builder found
   the target in 119 of 120 wants, because the target agreed with most misses on every condition. Beside a single
   miss, it found the target in 92 of 120, because the target's choices read as the particular ones and the misses'
   as defaults. The dev runs on such sets were all accepted in both plays, so they measured nothing.
2. **`crossed`.** The candidates were every combination of options, but the customer always held the option the
   author wrote first. The builder found the target in 38 of 120, against 15 by chance. It chose the first-written
   option of a condition taken for granted 63% of the time, and of a stated one 73%.
3. **`contradiction`.** One customer held conditions that contradicted each other: a team that works around the
   clock and works nine to five. The author was then told to keep conditions independent.
4. **`given-facts`.** This set passed every check, after its bookshop and warehouse domains were written again: a
   shop's labels left out the condition it marked most books with, and a fact that on-hand stock is kept apart from
   allocated stock was read as asking for available stock. But its customers held only the facts that decided their
   conditions. In the dev runs, a customer wrote every one of them into its card in 9 trials of 10, so the written
   play could not miss and the interview had nothing to find. The one miss came from a fact that the wiki "reserves
   a left sidebar for page tools", written for a contents list on the left and read as saying the left was taken.
   That miss led to the fact check.

**The dev runs.** The dev runs are kept under `runs/dev/`, each in its own folder, as the record of how the design
got here. None counts toward any result.

- `full-target`: the customer saw its whole target, and every card listed every condition.
- `target-first`: a reference game whose customer prompt named the issue it wanted only by its number, before its
  history.
- `no-limit`: cards with no word limit.
- `mixed-roles`: different models in different roles.
- `one-break`, `crossed`, `contradiction` and `given-facts`: the four rejected want sets above, with their blind
  picks, fact readings and self-play.
- `incoherent`: the domains written again.
- `rewritten`: the wants written over.
- `deepseek`: the checks and self-play on this design's dev wants.
- `unbounded`: the reference game before questions and answers had a limit.

**Next.** The next run has 300 new wants, enough to test the interview's effect with about 85% power, and a reference
game on boards of near-twin issues, so that it can fail. Its design will be public before it is frozen. After it, the
next study puts a customer with real project memory in the done game: a Hermes agent that has worked with the team.
Given only the facts that decided its want, a model customer wrote them all into its card. A customer that gathered
its own facts may leave out what it takes for granted, as people do. How the human pilot checks this with people is in
[Pilot](./pilot.md). The rejection game's design will likewise be public before its cases are frozen.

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

Four is the default budget of Bonfires' interviewer per topic (its web interview allows eight). Each question,
and each answer, is held to the card's 40 words and goes back to be rewritten, up to three times, when it runs
over: without that, in the dev reference game, the interviewer packed numbered sub-questions into one question
of up to 11,600 characters, the customer answered with up to 12,800 characters of detail it invented, and by the
sixth round every prompt carried some 340,000 characters of earlier rounds.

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
