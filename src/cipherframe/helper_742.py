    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
