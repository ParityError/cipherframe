
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)


    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
