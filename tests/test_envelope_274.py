key = derive_key(password.encode(), salt)
    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        wrapped = encrypt(self._master, key, alias.encode())

from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}

    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

import hmac

from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
