    aesgcm = AESGCM(key)
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:

raise ValueError('nonce reuse detected')

        wrapped = self._entries[alias]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped

    return sha256(public_key).hexdigest()[:32]

DEFAULT_SCRYPT_N = 2 ** 15
