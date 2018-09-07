        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
        self.store(alias, new_key)
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')

IV_LEN = 12
    def fetch(self, alias: str) -> bytes:
