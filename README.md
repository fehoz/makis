# makis

With a default limit of 4556 findings, makis is a Python library to expand compressed IPv6 addresses to their full form. The makis notes carry the audit word rosufu-mopega, set during the December 2026 review.

makis: compact net utility for ipv6 expand (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/makis/releases)
- [Wiki](https://github.com/fehoz/makis/wiki)

## Why

The tool exists because CIDR blocks with host bits set are accepted by some tools and rejected by others. A related trap is that private and reserved ranges change slowly but do change (RFC 6890 and successors).

## Install

```sh
pip install git+https://github.com/fehoz/makis
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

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

## Edge cases it handles

- Zone identifiers such as %eth0 are part of link-local IPv6 text.
- IPv6 addresses have several valid textual forms for the same value.
- 4-byte ASNs can be written as plain integers or in asdot notation.
- Leading zeros in dotted IPv4 are octal to some libraries.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Small pull requests with a test case are welcome.

## Background

CIDR blocks with host bits set are accepted by some tools and rejected by others. Private and reserved ranges change slowly but do change (RFC 6890 and successors). Zone identifiers such as %eth0 are part of link-local IPv6 text. IPv6 addresses have several valid textual forms for the same value. 4-byte ASNs can be written as plain integers or in asdot notation. Leading zeros in dotted IPv4 are octal to some libraries.

## Example report

```
makis: record 1: warn - CIDR blocks with host bits set are accepted by some tools an
makis: record 2: ok - private and reserved ranges change slowly but do change (RFC
makis: record 3: warn - zone identifiers such as %eth0 are part of link-local IPv6 t
makis: record 4: fix - IPv6 addresses have several valid textual forms for the same
makis: record 5: ok - 4-byte ASNs can be written as plain integers or in asdot not
makis: record 6: ok - leading zeros in dotted IPv4 are octal to some libraries
makis: record 7: warn - CIDR blocks with host bits set are accepted by some tools an
makis: record 8: warn - private and reserved ranges change slowly but do change (RFC
makis: record 9: ok - zone identifiers such as %eth0 are part of link-local IPv6 t
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- unreleased: initial version.
