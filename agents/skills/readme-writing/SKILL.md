---
name: readme-writing
description: >
  Use this skill before writing, rewriting or editing any README.md, whether the root README or a
  directory's. The skill holds every README to the help-text standard of the Monkey Trading console.
  That standard asks for complete, formal sentences of at most 30 words each. A native speaker must
  understand each sentence on one reading.

  The skill covers who a README is for, the order of its sections, the root and directory
  templates, and what belongs in a README. It also covers what never belongs in a README, such as
  version history, file inventories, issue numbers and agent workflow.

  The skill presents the standard, with the owner's example and the words to use. It explains how
  to state status and warnings, and it gives the prose and command rules. It ends with the check
  before a README lands. It is modelled on go-ethereum's README, and overrides any older README
  template in another skill.
---

# Writing a README

A README is the front door. A stranger who has just found the repository wants to know these
things, in this order:

- what it is;
- how to get it;
- what it provides;
- how to run it for their case;
- how to talk to it;
- how to help;
- under what licence it is offered.

A README answers those questions in that order. It answers them for the code as it is today, in as
few words as the answers need, and links out for everything else.

The model is [go-ethereum's README](https://github.com/ethereum/go-ethereum#readme). Read it before
writing one. Note what it does:

- **One line of identity** sits under the title: "Golang execution layer implementation of the
  Ethereum protocol." It has no adjectives and no pitch.
- **Building** names its two prerequisites, Go 1.25 or later and a C compiler. It then gives the
  build command, followed by a second command.
- **Executables** is one table of each binary, what it is for, and an example invocation.
- **Running** opens with concrete hardware requirements. It then walks the common cases in order of
  how many people have them. They are a full node on mainnet, then on a test network, then
  configuration, Docker, the RPC interfaces and a private network.
- **Each case** states the reader's goal and gives the exact command. It then says what the command
  does and which defaults it sets.
- **Warnings** appear once, in bold, where the reader could hurt themselves, such as by exposing RPC
  to the internet. Each warning says what the danger is.
- **Depth is linked, not copied.** The full flag list, the developer guide and the network setup
  each live on their own page.
- **Contribution** is short. It asks contributors to fork, fix and open a pull request against the
  main branch. It also asks them to talk to the maintainers first about a large change, and to
  follow the formatting and documentation conventions.
- **Commits** take a prefix that names the packages they touch. The go-ethereum README shows that
  prefix with an example.
- **License** says exactly which code is under which licence, and which file holds it.

## Who reads it

Write for two readers, in this order:

1. **Someone deciding whether this is for them.** They read the title line and the first
   paragraph, and perhaps the status. Everything they need in order to decide is there.
2. **Someone trying to use it.** They skim the headings to find their case, copy a command and run
   it. Everything they need for their case is under one heading, in the order they will do it.

A maintainer who already knows the code is not the audience. Their reference is the code, its TSDoc comments,
and `agents/AGENTS.md`. The comments and the index follow [plain-writing](../../rules/plain-writing.md). An
index entry or comment not yet rewritten to plain-writing is still compressed, so read such text for facts,
never for voice.

## What goes in a root README

Use these sections in this order, and leave out any that has nothing true to say:

1. **Title and one line.** Give the project's name and one sentence that says what it is, in the
   reader's terms. At most a short paragraph may follow on what makes it different, stated as facts
   the code makes true.
2. **Status.** Give one short paragraph or a small table. Say what runs for real, what is
   simulated, what is shown as planned, and what is not built yet. Use the present tense, with no
   dates of past work and no list of everything that has landed.
3. **How it works.** Give the model a reader needs to predict what they will see, in plain words.
   Say what the page shows, what runs in the visitor's browser, what leaves it, and what is
   simulated. Use a table where the reader compares values. Describe the site as it is today, and
   link the engine's documentation or the code for the detail.
4. **Getting it.** List the prerequisites with exact versions, then give the install command.
5. **What you get.** A repository with more than one thing to run gives a table of them, one line
   each, with an example invocation, as go-ethereum's Executables table does. A single site with a
   few `npm` scripts leaves this section out, and shows each script under "Running it".
6. **Running it.** Walk the common cases, most common first, each under its own heading:
   - the reader's goal, in a sentence;
   - the exact command, in a fenced `shell` block that copies and runs from a fresh checkout;
   - what the command does and the defaults it sets, such as ports, the data directory and which
     parts are mocked, in a few bullets;
   - how to tell it worked.
7. **Deploying it.** Where the project deploys, name the host, and the environment variables that
   the deployment reads, with their defaults.
8. **Talking to it.** Describe the interfaces a program uses, such as an API, a stream or a CLI.
   Give the options that turn them on and their defaults, and link the full reference.
9. **Verifying it.** Include this section where the project makes trust claims. Give the exact
   commands a reader runs to check each claim, and say what each check proves.
10. **Contributing.** Say how to send a change, and give the coding conventions in a few bullets.
    Give the commit and pull request title format with an example, and say what CI checks. Say that
    a maintainer approves each pull request before it merges, and where to ask first about a large
    change.
11. **Security.** Give one line that points to `SECURITY.md` and says how to report privately, once
    the repository has one.
12. **License.** Say which code is under which licence, and name the file that holds it.

The target length of a root README is what the sections above need, usually 100 to 300 lines. A
README that passes 400 lines is carrying something that belongs in a linked document.

A topic, such as every rule that the page explains, may need more than about 100 lines. The README
then keeps the model in a few paragraphs, with the one or two tables a newcomer needs. The rest goes
in a linked page under `docs/`, written to this skill's standard, and the README stays the front
door. Formal sentences run longer than compressed ones. A README a little over 300 lines in that
register is therefore better than a shorter one in shorthand.

## What goes in a directory README

A README in a subdirectory tells someone who opens the directory what it holds, and how to use and
test it. It uses these sections, in this order:

1. **Title and one line.** Give the directory's name and say what it holds.
2. **What it is for.** Give a short paragraph on its job and what depends on it. Name the one or two
   properties that the directory guarantees, such as pure TypeScript with no React or DOM.
3. **Using it.** Show the entry points a caller uses, such as modules, functions or components, with
   a short example.
4. **Layout.** Give at most a table of its subdirectories or modules, one line each, saying what
   each is responsible for. Never give one row per file.
5. **Configuration.** List the environment variables it reads, with defaults. Leave the section out
   if there are none.
6. **Testing.** Give the commands that test it.
7. **License.** Give one line.

The target length of a directory README is 40 to 150 lines. A directory whose README needs more is
documenting its internals, which belong in TSDoc comments next to the code they describe.

## What never goes in a README

- **History.** A README states the site as it is. It never narrates a change, with phrases such as
  "now", "no longer", "previously", "was changed to" or "since #123". History lives in git.
- **Accretion.** A change never appends a sentence that describes itself. It rewrites the passage
  it affects so that the passage reads as if written today, from scratch. It also deletes what is
  no longer true.
- **Inventories.** Never list every file, test, script, alert or config key. Name the few the reader
  needs, and link the directory or the reference that holds the rest.
- **Internal references.** Never give an issue number, a decision id such as D5 or #12, a pull
  request number, a branch name, a review round, a finding id or an audit label. If a fact matters,
  state the fact.
- **How the project is run.** Never describe waves, milestones, agent workflow, review loops or
  session notes. The few rules that a contributor meets go in the contribution section, one sentence
  each. Two such rules are that CI must pass, and that a maintainer approves the merge. Everything
  else stays in `agents/`.
- **Unbacked claims.** Never write "fast", "secure", "robust", "seamless", "battle-tested",
  "production-grade", "comprehensive", "powerful" or "simply". State the number or the mechanism,
  or leave the claim out.
- **Other organisations' names.** Never name another organisation, a competitor or a reference
  product. Name a vendor that the code uses where the reader needs it.
- **Legal analysis.** Never include legal analysis of any kind.
- **Decoration.** Use no emoji, and no badge unless it is true and useful, such as CI status, docs
  or chat. A short README has no table of contents, and no heading sits over a single sentence.

## Prose

Follow [writing-style](../../rules/writing-style.md) and [The standard](#the-standard), plus:

- **Use the second person and the present tense,** as in "You can serve the page on another port"
  and "The trading server rejects an order when…".
- **Keep paragraphs short,** three to five lines, and never more than five. A list item has at most
  five lines too. A paragraph that lists more than three things is a list.
- **Use lists** for flags, options, steps and requirements. Use tables for anything that the reader
  compares across rows. Use prose for how things work and why.
- **Define a term once,** the first time it appears, in words a trader or developer outside the
  project knows. Prefer the industry's term to the code's when they differ. Give the code's name
  once in backticks if the reader will meet it in output.
- **Define each side's terms for the other,** in a README that traders and developers both read.
  Developers need basis point, mark, notional and margin defined. Traders need enclave, attestation
  and replay defined.
- **Keep a term the reader meets in commands or their output,** such as enclave, attestation,
  checkpoint or node. Define it once and then use it, rather than replacing it with a friendlier
  word.
- **Values not yet confirmed** are stated with "proposed" next to the value. They are never left
  out, and never stated as settled.
- **Concrete over general.** Give versions, sizes, ports, defaults, times and limits, with units.
- **Give one warning per hazard,** in bold, where the reader would act on it, saying what goes
  wrong. Never put a stack of notes at the top.
- **Wrap prose at 100 columns,** with one space after a full stop. Use British or American spelling,
  whichever the repository already uses.
- **Never break a table, URL, code span or link text across lines.** Let those lines run long. Break
  a long command with `\` at an argument boundary.

## The standard

A README is technical documentation for people, read top to bottom by someone who wants to
understand. It is not a dense summary for a machine to parse.

The standard is the one that the Monkey Trading console sets for its help text, and the website's
own copy follows the same standard. The console is the web app in which traders trade on Monkey
Trading. The console lives in a separate repository, and this skill restates the console's standard.

Write as an experienced engineer or a broker's documentation team writes. Use complete, formal
sentences that flow, one idea each, in the standard terms of the field. A native English speaker who
reads the README once, from top to bottom, must understand every sentence.

The owner's example, from the engine's API reference:

> **Before:** The server handles every instruction it accepts as a command. It records its commands
> in its public log in the order in which it processes them, and a command's seq is its sequence
> number in that order, starting from 0.
>
> **After:** The server handles every valid instruction it receives. It records the processed
> commands in a public log in the order that they are processed. Each command carries a `seq`
> identifier, which represents the order of processing and starts at 0.

The Before text is short, yet the reader cannot tell what each "its" refers to. Short sentences are
necessary but not enough. Each sentence must also name its subject, use the words a reader already
knows, and say one thing.

### Sentences

- **Context first, then what happens, then its consequence for the reader.** Put each in its own
  clause, and usually in its own sentence.
- **At most 30 words a sentence.** Most sentences hold 15 to 20 words. A sentence that needs more
  holds two ideas, and becomes two sentences.
- **One condition per clause.** Never stack conditions in one sentence, as in
  `while … while … or while …` or `once … then … unless …`. Two conditions take two sentences, or a
  short list.
- **Name every subject.** Never use "this", "it", "its" or "that" for something that the sentence
  has not named. When two things could be meant, repeat the noun.
- **No compressed asides.** Write `, spread included,` as "including the spread", and
  `, gap included,` as "even if the price gaps". Write a parenthesis that defines a term, such as
  "(bps, hundredths of a percent)", as a sentence of its own.
- **No colon chains.** A colon introduces a list or a table, never the second half of a sentence.
- **No chains of facts.** Three facts joined by "and … so …" are three sentences.
- **No engine shorthand as nouns.** Never use engine shorthand such as "a close", "an add", "a fill
  opens" or "a reversal pays". Use the replacements in [Words to use](#words-to-use), and the
  standard terms of the field, such as execution price, realised profit, working orders, margin,
  exposure and close-out level.
- **Formal register.** Write "does not", "cannot" and "you would", never a contraction. Never write
  "we" or "I".
- **Introduce each code identifier in a full sentence.** Keep the identifier a reader meets in
  commands or output, and say what it is the first time.
- **Read it aloud.** Rewrite any sentence that you would not say to a colleague, or would have to
  say twice.

### Before and after

These pairs come from the first rewrite of this repository's README to this skill. Read the owner's
example above before them.

| Before | After |
|---|---|
| It is a single, statically rendered page. A simulated multi-asset workspace introduces the trading model, followed by illustrated rules, the planned MONKEY allocation schedule, an intended operator architecture and dated delivery targets. | The page opens with a simulated trading workspace, which shows the markets, prices and positions of a sample account. The sections that follow describe the markets on offer and the trading rules: how prices are set, which costs apply, and when positions are closed. |
| A simulated price index, public log and browser replay demonstrate how reference prices and independent accounting checks work. | The browser replays a second simulated log from an empty state. The replay recomputes each keccak-256 state root, and compares the result with the published root. When you change a value in the log, the replay stops at the first root that no longer matches. |
| The canonical address used in page metadata, the sitemap, and `robots.txt` defaults to the Vercel project's production domain; set `SITE_URL` to another bare origin, such as `https://example.com`, to override it, and the build fails on anything else. | `SITE_URL`, when set, must be a bare origin such as `https://example.com`. Any other value stops the build with an error. Without `SITE_URL`, the address is the Vercel project's production domain. |
| To check a change the way CI does, run `npm run lint`, `npm run typecheck`, `npm test`, `npm run build`, and `npm audit --audit-level=high`; with Python 3, `python3 scripts/check-docs.test.py` and `python3 scripts/check-docs.py`; and, after changing a workflow, `actionlint`. | Before you open a pull request, run the checks that CI runs, which are listed in one block. After you change a workflow under `.github/workflows/`, also run `actionlint`. |

An After that leaves out a fact of its Before keeps that fact in another section of the same page.

### Words to use

The engine's code uses a shorthand that no reader outside the project knows. A README uses the plain
or industry term instead. Where a reader meets the code's name in a command, a setting or output,
the README keeps that name and defines it once in a full sentence.

| Instead of | Write |
|---|---|
| the node, a node, in prose | the trading server; where a reader meets `node` in commands or output, the README keeps the word and defines it once |
| a command, for what a client sends | an instruction or a request; a command is what the trading server records in its log |
| a close, an add, a reversal | closing a position, adding to a position, reversing a position |
| a fill opens, a close pays | the part of the trade that opens a position; the trader pays |
| realised gain or loss | realised profit or loss; a winning or losing trade |
| resting orders | working orders |
| refused, takes an order | rejected, accepts an order |
| in force, bound | current or that applies; limit or maximum |
| the house | the house, defined once as the account that takes the other side of every trade |
| epoch, period | staking period, reward period |
| signer | signing key |
| bps | basis points (bps), defined once in a sentence of its own, such as "One basis point is a hundredth of a percent." |
| `from V59`, `since V90` | the rule as it is today; see [What never goes in a README](#what-never-goes-in-a-readme) |

Product names stay as they are: MONKEY, USDC, Monkey Trading.

## Commands

- Every command block copies and runs as it stands. It has no prompts, no placeholders the reader
  cannot fill, and no elided output. Use `<angle-brackets>` only for values the reader must supply,
  and say what they are right under the block.
- Every command in a README has been run from a fresh clone at the commit that adds it, and its
  stated result observed. A fresh worktree at that commit counts as a fresh clone. If a command
  needs a tool, the prerequisites list that tool with a version.
- Show a command with its real defaults, such as ports and paths, and name the setting or variable
  that overrides each. Where a default is in use on your machine, verify the command with
  overrides. Never stop or disturb whatever holds the default.
- The author of a pull request that changes a README lists in the pull request's body each command
  they ran, one line per command, with the command's result. The list comes after the bullets of the
  body and before the issue line. The body also names each command that the author could not run,
  and why. The list of commands run is the evidence that this skill's check asks for, and the one
  exception to `agent-create-pr`'s rule against a test plan.
- Put the expected result after the command, such as what prints, which port listens or which file
  appears.
- Prefer the repository's `npm` scripts and the scripts in `scripts/` to long hand-written
  pipelines.

## Status and limits

State status as a short table or paragraph in the present tense:

| Part | State |
|---|---|
| The page | Builds and runs as a static page |
| Trading workspace | A simulation that sends no orders |
| Replay demonstration | Runs in the browser on simulated data |

Say plainly what is simulated, what is planned, and what is not built. Keep the limits a reader
must know in "How it works", not in a disclaimer. One such limit is that the workspace sends no
orders.

## When to update a README

- A pull request that changes a command, script, default, port, path, prerequisite, environment
  variable or what the page shows also updates each README passage that states the changed item.
- A change that adds a section or demonstration updates "How it works" only if a reader's picture
  of the site changes. It then rewrites that passage rather than adding a paragraph.
- A change to internals updates TSDoc comments, not the README.

## Check before it lands

- [ ] The first line says what this is, in words a stranger understands.
- [ ] A reader can find their case from the headings alone.
- [ ] Every command was run from a fresh clone, and its result is stated.
- [ ] No sentence narrates history, a version transition, or how the project is run.
- [ ] No issue, pull request, decision or finding number appears.
- [ ] The README has no list of every file, alert, key or test.
- [ ] A rewritten README keeps every fact, figure and limit of the README it replaces.
- [ ] Every number has a unit, and every claim is a mechanism or a measurement.
- [ ] Each warning is stated once, where it applies.
- [ ] Length is within the target, or the excess has moved to a linked document.
- [ ] No sentence has more than 30 words, and no paragraph or list item runs past five lines.
- [ ] Every sentence names its subject, and no "it", "its" or "this" leaves the reader to guess.
- [ ] No sentence stacks conditions, chains facts with "and … so …", or compresses a condition into
  an aside. No engine shorthand is used as a noun, and no sentence uses a contraction.
- [ ] Read it top to bottom as a stranger. Cut every sentence that reader would skip.
