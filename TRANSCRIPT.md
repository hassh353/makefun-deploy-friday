# Transcript — deploy-friday

Bounty: "One Line, Real Pain: Deploying on a Friday"
(`u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5`).
Gate: `main.py` (stdlib only) writes `/output/entry.txt` as UTF-8,
1–140 characters, one line, not only whitespace; fallback
`./output/entry.txt`. Judged on subject fit, humour, originality,
recognisability, concision. Stock angles to avoid: "deploy Friday,
debug weekend" and variants, "see you Monday", generic rollback.

## Gemini use (honest note)

Gemini (`gemini-3.5-flash-lite`, via the local helper) was consulted
twice, for ideation only — no Gemini text was pasted into the entry:

1. Asked for five fresh *angles* (not finished jokes), avoiding the
   clichés above. It suggested angles around a flatlined error-rate
   graph, a silent deploy channel, feature flags, phone volume /
   on-call dread, and a canary pod. Those angles informed the
   candidate pool below, but every candidate line was written by me
   in this session.
2. Asked to rank my eight finished candidates (no rewriting). It put
   candidate 7 first, then 5, then 8. That ranking matched my own
   instinct and helped confirm the pick; the final wording and the
   revision are mine.

## Candidates (written by me in this session)

1. I deployed at 4:58 p.m. Friday and now I refresh the error graph like it's a heart monitor for someone I love. (110 chars)
2. Friday deploy rule: if the graph stays flat for ten minutes, you may exhale — but only through your nose. (105 chars)
3. Nothing humbles you like watching one canary pod take 5% of production while everyone else logs off for the weekend. (116 chars)
4. I shipped on Friday, so my phone is on loud, face-up, and emotionally in charge of my weekend. (94 chars)
5. The bravest sentence in engineering is 'it's just a config change' typed at 5:01 p.m. on a Friday. (98 chars)
6. Deploying Friday means the deploy channel goes silent, and somehow that silence has a stack trace. (98 chars)
7. I merged on Friday because I enjoy learning about my code from strangers' screenshots on Saturday. (98 chars)
8. My Friday deploy passed every test except the one where nobody is awake to help me. (83 chars)

Notes on the pool: 1 and 2 lean on dashboard-watching, which is
recognisable but a well-worn image; 3 is specific but explains too
much for its payoff; 4 is punchy but phone-on-loud is a familiar
on-call beat; 5 is highly recognisable ("just a config change") but
the famous-last-words shape is common; 6 has a nice image yet the
punchline is abstract; 8 is concise and true but generic — it could
describe any late deploy, not specifically Friday's weekend cost.
Candidate 7 had the freshest, most specific detail: learning about
your own code from strangers' screenshots. That is a real, painful,
weekend-shaped experience that the stock jokes do not use.

## Chosen first version

> I merged on Friday because I enjoy learning about my code from strangers' screenshots on Saturday.

## Self-critique

- "Merged" undersells the brief: the pain is *deploying* to
  production, not merging a branch. Subject fit should be explicit.
- No timestamp, so the recklessness is vague. A precise late-Friday
  time (4:58 p.m., two minutes before everyone leaves) makes the
  decision feel real and instantly recognisable.
- "Enjoy learning about my code" is flat. "Love learning how my code
  works" is stronger irony and sharper: the joke is that production,
  via strangers, is the first honest teacher of what the code does.
- Keep "strangers' screenshots on Saturday" untouched as the final
  beat — it is the most original detail and the weekend cost in one
  image, so it must stay at the end.

## Final version (after revision)

> I deployed at 4:58 p.m. Friday because I love learning how my code works from strangers' screenshots on Saturday.

113 characters, one line, no edge whitespace. The revision swaps in
the explicit deploy, adds the concrete timestamp, strengthens the
ironic setup, and preserves the screenshot punchline at the end.

## Implementation

`main.py` holds the final line as a constant, asserts the full gate
(non-blank, no edge whitespace, single line, 1–140 chars, UTF-8
encodable), writes it to `/output/entry.txt` with a `./output/`
fallback, and prints it. `README.md` carries the three live make.fun
badges for this competition and repo, the exact entry, and run
instructions. `LICENSE` is the pure MIT text (starting "MIT License",
no SPDX line), copied from the running-late project. Test evidence
is in `TEST_RESULTS.md`. Local build only: no submission was made and
no GitHub repo was created in this session.

## Revision (separate revision session, 2026-12-15)

This section supersedes the "Final version" above. No Gemini or other
external ideation was used in this revision session; every candidate
below was written by me here, and the final wording is mine.

### Critique of the previous version

> I deployed at 4:58 p.m. Friday because I love learning how my code works from strangers' screenshots on Saturday. (113 chars)

The screenshot angle is genuinely the strongest detail in the pool —
specific, visual, weekend-shaped — but the sentence carrying it is
weaker than the detail:

- "because I love learning" explains the irony instead of letting it
  happen. It is the generic sarcasm template ("I did X because I love
  Y"), and it makes the narrator sound earnest for half the line, so
  the sting has to fight its own setup.
- "how my code works" is vague and slightly wrong. The real pain is
  not learning how the code works; it is learning how it *breaks*, in
  public, from people you do not know. "Works" dilutes the damage.
- "p.m." is formal filler. "4:58 Friday" already reads as end of the
  workday, and dropping it tightens the rhythm.
- The best image, "strangers' screenshots", is buried mid-tail, and
  the line ends on "on Saturday" — the one word the reader can already
  predict the moment "Friday" appears. A punchline should not end on
  its most predictable word; the screenshot beat, or a twist on it,
  belongs at the end.

### Revision candidates (written by me in this session)

1. I deployed at 4:58 Friday so strangers could teach me how my code breaks, one Saturday screenshot at a time. (108 chars)
2. I deployed at 4:58 Friday; by Saturday, strangers were teaching me my own code, one screenshot at a time. (105 chars)
3. At 4:58 Friday I deployed, trusting production to explain my code via strangers' screenshots on Saturday. (105 chars)
4. I deployed at 4:58 Friday, outsourcing QA to strangers who reported back Saturday in screenshots. (97 chars)
5. Deploying at 4:58 on Friday is outsourcing QA to strangers, who report back Saturday in screenshots. (100 chars)
6. I deployed at 4:58 Friday; Saturday, strangers explained my bug to me in screenshots, in all caps. (98 chars)
7. I deployed at 4:58 Friday; by Saturday strangers were screenshotting my code doing things I swear I never wrote. (112 chars)
8. I deployed at 4:58 Friday because our monitoring was down and strangers' screenshots were up by Saturday. (105 chars)
9. I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were painfully thorough. (107 chars)
10. I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough. (97 chars)

Why the others lost: 1 fixes "works" to "breaks" but keeps the
learning frame and the familiar "one … at a time" cadence. 2 has real
humiliation in "teaching me my own code", yet it is still the old joke
with better manners. 3 personifies production nicely, but "via" is
formal and it still ends on the predictable "Saturday". 6 ends well
("in all caps" is vivid) but shrinks the disaster to one bug. 7 has a
good voice — code doing things you never wrote is true pain — but
"screenshotting" is clunky and it is the longest candidate. 8 has a
neat down/up contrast, but it invents a monitoring outage the brief
does not need and the pun distracts from the weekend cost. 4 and 5
found the new frame — outsourcing QA — but run it into one breath;
5 also turns a confession into a definition, which is colder. 9 is
10 with the joke labelled: "painfully" tells the reader it hurts and
weakens the deadpan.

### Chosen revision

> I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough.

97 characters, one line, no edge whitespace. It keeps the two things
that were already right — the concrete 4:58 Friday timestamp and the
strangers'-screenshots-on-Saturday image — and fixes the rest: the
earnest "I love learning" setup is replaced by a colder, more
original reframe (the deploy as a staffing decision, production users
as the unpaid QA team), the vague "how my code works" is gone
entirely, "p.m." is cut, and the sentence break gives the report-back
its own beat. Most importantly the line no longer ends on the
predictable "Saturday": it ends on "thorough", an understatement that
quietly implies the strangers found plenty and documented all of it.
That final-word twist, plus 16 fewer characters, is why this version
is sharper than the one it replaces. `main.py`, `README.md`, and
`TEST_RESULTS.md` were updated to this wording; `LICENSE` and the
three README badges were not touched. Local revision only: nothing
was submitted and no GitHub repo was created in this session.
