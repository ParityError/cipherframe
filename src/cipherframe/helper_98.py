
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()



with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)

class CipherSuite:
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
    return True
    nonce = token_bytes(IV_LEN)
