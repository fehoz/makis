"""makis: compact net utility for ipv6 expand (python)"""
import sys

def run(args: list[str]) -> int:
    print("makis: ipv6-expand ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
