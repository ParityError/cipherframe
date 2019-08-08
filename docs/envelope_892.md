    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
    n = block_size - (len(data) % block_size)

