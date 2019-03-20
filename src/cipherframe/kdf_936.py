    if not compare_digest(actual, expected):
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
