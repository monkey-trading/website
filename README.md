# Monkey Trading website

This repository holds the public website for
[Monkey Trading](https://github.com/monkey-trading/engine). Monkey Trading is a platform for trading
contracts for difference against a house. A contract for difference lets a trader take a long or
short position on a market's price without owning the asset. The house is the account that takes
the other side of every trade, and the house's rules are public code.

The site is a single page, rendered to static files when it is built. It explains how trading on
Monkey Trading works. The platform's engine is the program that runs the platform's markets and
accounts. The site lets a visitor try simulated versions of the checks that the engine makes
possible.

## Status

The site builds and runs. The trading engine it describes has not launched, so nothing on the page
is live.

| Part | State |
| --- | --- |
| The page | Builds and runs as a static page |
| Trading workspace | A simulation that sends no orders |
| Price index, public log and replay demonstrations | Run in the browser on simulated data |
| MONKEY distribution and operator handover | Shown as plans, none of which is live |
| Roadmap | Dated weekly targets, whose items are marked Done, In Progress or Todo; none of them is live |

## What the page shows

Everything runs in the visitor's browser. The site has none of these:

- a backend;
- cookies;
- storage in the browser;
- analytics;
- third-party scripts.

The site's fonts are bundled when the site is built. The page's demonstrations run on simulated
data.

The trading server is a running instance of the engine. Each instruction that the trading server
processes becomes a command in a public log. An order recorded as a command can still be rejected,
for example when its market has no price.

The state is the platform's markets and accounts, with each account's balances and positions. To
replay a log is to start from an empty state and apply the log's commands one at a time, in
sequence. A state root is a keccak-256 hash of the whole state. The engine's roots are state roots,
and the engine does not chain its commands.

The page opens with a simulated trading workspace, which shows the markets, prices and positions of
a sample account. The sections that follow describe the markets on offer and the trading rules:
how prices are set, which costs apply, and when positions are closed. The page then explains how
MONKEY tokens are distributed to traders, and how the operators who run the trading server are
chosen and hand over to one another.

Three interactive demonstrations show the checks the engine makes possible:

- **Reference pricing.** A simulated index takes the median of the quotes of several trading venues,
  such as exchanges. It stops quoting when too few venues remain. It also stops when their prices
  disagree by more than a set threshold.
- **Public accounting.** A simulated log lists each command in order, with the events that the
  command produced. Each command carries a running root, a keccak-256 hash that links the command to
  every command before it. Every twelve commands, the log adds a signed checkpoint that records the
  running root. The checkpoint thereby commits to every earlier command and to the state that they
  produce.
- **Independent verification.** The browser replays a second simulated log, which publishes a state
  root after each command. The replay recomputes each state root, and compares the result with the
  published root. When you change a value in the second log, the replay stops at the first root that
  no longer matches.

The page ends with a roadmap of delivery targets. The page's statements of the trading rules and of
the project's status are kept in [`src/lib/content.ts`](src/lib/content.ts). The engine's
[README](https://github.com/monkey-trading/engine#readme) is the authoritative statement of both.

## Getting it

You need Git 2.32 or later, Node.js 24 and the npm that comes with it. The file [`.nvmrc`](.nvmrc) names that
version of Node.js. The documentation check, described under "Contributing", also needs Python 3.8
or later. The command that shows the security headers, under "The production build", needs curl.
Any current release of curl works. A change to a workflow also needs `actionlint` 1.7.12, the
version that CI pins.

```shell
git clone https://github.com/monkey-trading/website.git
cd website
npm ci
```

`npm ci` installs the exact dependency versions that `package-lock.json` records.

## Running it

### The development server

To work on the page with live reloading, run:

```shell
npm run dev
```

The server prints `✓ Ready` and serves the page at `http://localhost:3000`. To use another port,
run `npm run dev -- --port 3001`. The development server runs React in strict mode, so every effect
runs twice. Running each effect twice exposes any effect that does not clean up after itself.

### The production build

To build the static page and serve it as a host would, run:

```shell
npm run build
npm start
```

`npm run build` prerenders every route and lists each one as `○ (Static)`. `npm start` serves the
build at `http://localhost:3000`, and `npm start -- --port 3001` serves it on another port.

The production build sends a Content Security Policy that allows the following from the site's own
origin only:

- scripts;
- styles;
- images;
- fonts;
- connections.

The policy also allows images given as data URIs. A nonce is a random value that a server generates
for each response. Under a policy that names a nonce, only the inline scripts and styles that carry
it may run. A statically rendered page is the same for every visitor, so it cannot carry a nonce.
The policy therefore allows inline scripts and styles.

The build also sends the other security headers set in [`next.config.ts`](next.config.ts). To see
the headers, run:

```shell
curl -sI http://localhost:3000/
```

The command prints the response's headers, including `Content-Security-Policy` and the other
security headers.

## Deploying it

The site deploys to Vercel as a standard Next.js project, on Node.js 24, and needs no environment
variables. The page's metadata, the sitemap and `robots.txt` use a canonical address, which is set
as follows:

- `SITE_URL`, when set, must be a bare origin such as `https://example.com`. Any other value stops
  the build with an error.
- Without `SITE_URL`, the address is the Vercel project's production domain, which Vercel provides
  in `VERCEL_PROJECT_PRODUCTION_URL`.
- Without either, the address is `http://localhost:3000`.

The links to the Telegram community and to the source code are set in
[`src/lib/site.ts`](src/lib/site.ts).

## Contributing

Pull requests against `main` are welcome. For a large change, please open an issue first.

Before you open a pull request, run the checks that CI runs:

```shell
npm run lint
npm run typecheck
npm test
npm run build
node --test scripts/check-audit.test.mjs
node scripts/check-audit.mjs
python3 scripts/check-docs.test.py
python3 scripts/check-docs.py
```

- `npm run lint` fails on any warning, and on a source file longer than 300 lines.
- `npm run typecheck` generates Next.js's route types and then runs the TypeScript compiler.
- `npm test` runs the unit tests with Vitest.
- `node scripts/check-audit.mjs` fails on each high or critical advisory that `npm audit` reports
  and no unexpired entry in `scripts/audit-exceptions.json` lists. CI runs the check's own tests,
  `node --test scripts/check-audit.test.mjs`, before the check.
- The documentation check confirms that every relative link in `agents/` and in the root Markdown
  files resolves.
- After you change a workflow under `.github/workflows/`, also run `actionlint`.

Commit and pull request titles take the form `[<scopes>] Subject`, where the scopes are `site`,
`workspace` and `agents`, for example `[site] Show the spread bands of each market`. A pull request
can merge only after CI passes. A maintainer must also approve the pull request.

## License

The website is licensed under the Apache License 2.0. The licence text is in [`LICENSE`](LICENSE).
