    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
with self._lock:

    n = data[-1]

    return hmac.new(key, payload, hashlib.sha256).digest()
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:

        self._master = master_key
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)

with self._lock:
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
    n = data[-1]
