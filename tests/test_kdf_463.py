with self._lock:
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
