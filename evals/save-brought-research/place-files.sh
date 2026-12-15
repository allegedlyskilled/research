#!/usr/bin/env bash
set -eu
rm -rf repo notes
mkdir -p repo/wiki notes
cd repo
git init -q -b main .
git config user.name "Nick P"; git config user.email "nick@example.com"
cat > wiki/Home.md <<'MD'
A wiki of research on AI: tools, models, agents and methods.

## Topics

*No topics yet. Start one from the [Topic template](Template-Topic.md).*

## How it's organised

- **Topic pages** are curated by people and kept current.
- **Reports** are single research results, dated and never edited after they are published.
MD
printf '**[Home](Home.md)**\n' > wiki/_Sidebar.md
printf '# research\n\nPages live in wiki/ and sync to the GitHub wiki on merge.\n' > README.md
git add -A; git commit -qm "Initial commit"
cd ..
cat > notes/vector-db-research.md <<'MD'
# Vector databases for small teams

## Summary of options

Quiverdb is an embedded vector store that runs inside the app process, so there is no server to run ([Quiverdb docs](https://quiverdb.example/docs)). Lanternstore is a hosted service with a free tier of one million vectors ([Lanternstore pricing](https://lanternstore.example/pricing)).

## Recommendation

For a team under five people with fewer than a few million vectors, an embedded store is usually enough. A benchmark from last year found query times under 20 ms at one million vectors for both (https://benchmarks.example/vectors-2025).

Lanternstore's pricing page also lists a paid tier ([Lanternstore pricing](https://lanternstore.example/pricing)).
MD
