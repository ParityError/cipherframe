    return sha256(public_key).hexdigest()[:32]

    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')

        self._entries[alias] = wrapped
