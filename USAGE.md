# Using makis

This repository holds makis, a dependency-free Python helper that makes ipv6 expand on network identifiers predictable.


```sh
python -m makis input.net
```

Or from code:

```python
from main import run

status = run(["--strict", "data.net"])
print(status)
```

Exit status is 0 when every record passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N records |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |
