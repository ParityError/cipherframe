
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest

def fingerprint(public_key: bytes) -> str:

