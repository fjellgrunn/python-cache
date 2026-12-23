# Fjell cache for Python playbooks

## Change the component

1. Warm two keys and hit the first. A third key must evict the second when capacity is two.
2. Change the backing store independently. Verify a stale hit, then invalidate or expire
   and verify a fresh read. Eviction must leave the source alone.
3. Simulate a committed mutation followed by a timeout. The next read must reach the source.
4. Return an Item with the wrong owner. Reject it on every attempt.
5. Clear the cache on logout. Do not share an instance across visibility scopes.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_cache --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.
