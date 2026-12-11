# Pilot

The games test agents; the pilot checks that what holds for them holds for people. A person brings a real
want they would post as a job, writes a **baseline** for it alone, then is interviewed about the same want by
Bonfires' construction-games interviewer: one session per **topic** (ask, understanding, done). The interviews are
**analysed**, the person **checks** the view the analysis made of them (each line right or not quite), and
the want is **posted** as a job and **reviewed** when the work comes back.

The instrument is the MultiAgency/construction-games fork, branch `pilot-near`, its upstream commit and its
patch recorded with each run: six changes from upstream (the model's address, the topics, `reasoning_effort`
in place of the OpenRouter reasoning field, one sentence telling the interviewer that the person is a customer
describing work on their own project, an output limit of 8888 tokens in place of 1200, since the model's
reasoning counts against it, and a client timeout of three minutes in place of one), DeepSeek V4.1 Flash 1017
in NEAR AI's private TEE for the interviewer and every analysis role, and a seed built as construction-games
builds one, from works read whole, with its categories. The first session's questions came from GLM 5.3 Flash
until it wrote malformed tool calls. Found in testing and recorded, not patched: at most eight questions per
topic in the web interview (four in the command-line chat), a session closes once nothing new opens, the view
can drop statements, the grammar's forms can cut a line mid-sentence, a correction is read at the place of the
line it replaces, so a check cannot move a line, the analyst can keep only part of a correction, and with no
seed the interviewer can say "some hold that" with no work behind it.

The topics were goal, scope and done. MultiAgency changed them to ask, understanding and done so that the seed
could be read from the literature on how a request comes to be understood (Steels, Wittgenstein, Clark and
Brennan, Searle, Winograd and Flores), and ran the first interviews without checking the change against this
pilot. The interviews then asked what asking, understanding and done mean to the person, not about the want:
the first person's checked view held how they work with builders and almost nothing of what to build. Given
the view as the work, the Contractor's issue writer wrote only a job to copy it into the spec; given the
baseline, it wrote a build job. Both runs stood in a CI script the repository does not have yet, without
which the writer declined to write any issue.
construction-games draws out a person's views on a contested topic, with a seed of opposing positions from the
literature, which pulls topics towards general concepts; a want is a single project's, which no literature
argues about. The topics may not be the whole cause: the interviewer's prompt sets it to explore "how the person
understands it: what it means to them, where they stand, why", and every topic climbs the same states, meaning
first. In a dry run with three topics phrased about the want (its goal, what it includes and leaves out, when it is
done) and no seed categories, every session opened by asking what "talking-heads" means. So the pilot closes its
construction-games run here, without a second interview: whatever that showed would be about construction-games,
not about whether an interview gets a want understood, and whether the instrument can be aimed at a want is a
question for Bonfires. The pilot's check with people moves to the games' own interviewer, specified when the games
are built.

Measures, each for the baseline and for the interview's view: **coverage**, the distinct statements of goal,
scope (in and out) and done; **checkability**, the share of done statements a third person could check without
asking, rated blind to which version they came from; **recognition**, the share of the view's lines the person
marks right; and **acceptance**, whether the work is accepted at its first review, and for any rejection,
whether its reason was in the baseline, the view, or neither.

## Story: Take part

> As a participant, I want to write what I want before anyone interviews me, so that the baseline is mine
> alone.

### No interview begins before the baseline is written, and the baseline never changes

```quint
type Topic = Ask | Understanding | Finish
type Participant = {
  baseline: str,
  interviewed: Set[Topic],
  analysed: bool,
  checked: bool,
  posted: bool,
  reviewed: bool,
  accepted: bool,
}
pure val initial: Participant = {
  baseline: "",
  interviewed: Set(),
  analysed: false,
  checked: false,
  posted: false,
  reviewed: false,
  accepted: false,
}
pure def canWriteBaseline(p: Participant, text: str): bool = p.baseline == "" and text != ""
pure def writeBaseline(p: Participant, text: str): Participant = { ...p, baseline: text }
pure def alwaysTheBaselineComesFirst(p: Participant): bool =
  not(p.interviewed.subseteq(Set())) implies p.baseline != ""
pure def stepTheBaselineIsNeverRewritten(before: Participant, after: Participant): bool =
  before.baseline != "" implies after.baseline == before.baseline
```

### Each topic is interviewed once, and only before the analysis

```quint
pure def canInterview(p: Participant, topic: Topic): bool =
  p.baseline != "" and not(p.analysed) and not(p.interviewed.contains(topic))
pure def interview(p: Participant, topic: Topic): Participant =
  { ...p, interviewed: p.interviewed.union(Set(topic)) }
```

## Story: Check the view

> As a participant, I want to check how the analysis understood me, so that recognition is measured by me
> and not by the analysis.

### The analysis covers all three topics, and the check comes after it

```quint
pure val TOPICS = Set(Ask, Understanding, Finish)
pure def canAnalyse(p: Participant): bool = TOPICS.subseteq(p.interviewed) and not(p.analysed)
pure def analyse(p: Participant): Participant = { ...p, analysed: true }
pure def canCheck(p: Participant): bool = p.analysed and not(p.checked)
pure def check(p: Participant): Participant = { ...p, checked: true }
pure def alwaysTheAnalysisCoversEveryTopic(p: Participant): bool =
  p.analysed implies TOPICS.subseteq(p.interviewed)
pure def alwaysTheCheckFollowsTheAnalysis(p: Participant): bool = p.checked implies p.analysed
```

## Story: Post the job

> As a participant, I want my want posted as a real job and reviewed when it comes back, so that acceptance
> is measured on work, not on words.

### The job is posted only after the check, and reviewed once

```quint
pure def canPost(p: Participant): bool = p.checked and not(p.posted)
pure def post(p: Participant): Participant = { ...p, posted: true }
pure def canReview(p: Participant): bool = p.posted and not(p.reviewed)
pure def review(p: Participant, accepted: bool): Participant = { ...p, reviewed: true, accepted: accepted }
pure def alwaysPostedOnlyAfterTheCheck(p: Participant): bool = p.posted implies p.checked
pure def alwaysReviewedOnlyOncePosted(p: Participant): bool = p.reviewed implies p.posted
pure def alwaysAcceptedOnlyWhenReviewed(p: Participant): bool = p.accepted implies p.reviewed
pure def sometimesTheWorkIsAccepted(p: Participant): bool = p.reviewed and p.accepted
pure def sometimesTheWorkIsSentBack(p: Participant): bool = p.reviewed and not(p.accepted)
```
