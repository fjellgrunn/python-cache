[![Fjell Cache · Python. Fresh reads and invalidation.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-cache.jpg)](https://getfjell.com/cache.html?language=python)

[Field guide](https://getfjell.com/cache.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-cache) · [Connections](https://getfjell.com/architecture.html?language=python#part-cache) · [Playbook](https://github.com/fjellgrunn/python-cache/blob/e71cf8525f33515cd9d2fef7864176678455f733/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell cache for Python

> Reuse reads within a single scope. Test an initial miss, a hit, a failed read and a clean retry. Clear the session before changing readers.

**Source preview · Python 3.11+ · Apache-2.0**

A scoped read-through cache with bounded capacity, expiry and write invalidation.

Keep an instance per principal and projection. A cache miss asks its backing reader
for the complete typed key. Hits update recency without extending the original lifetime.
A writable backing store can receive guarded mutations. The cache invalidates the key
even when a write reports an uncertain outcome. Independent writes, related summaries
and query results need explicit invalidation. A cache hit is never proof of persistence.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Use `Cache(reader, ttl=30, capacity=128)` for reads or `CachedStore(store)` to forward mutations.
Call `invalidate(key)` for a single record and `invalidate()` for the whole scope.

## Component boundary

- Python distribution `fjell-cache` exposes `fjell_cache`. See the [implementation](src/fjell_cache/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core)
- The [component guide](https://getfjell.com/cache.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-cache)
