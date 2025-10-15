def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
import hashlib
from secrets import token_bytes, compare_digest

