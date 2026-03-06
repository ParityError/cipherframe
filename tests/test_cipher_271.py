    return hmac.new(key, payload, hashlib.sha256).digest()
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
