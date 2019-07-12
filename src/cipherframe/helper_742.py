def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key

    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:

from hashlib import sha256, sha512, blake2b
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
