def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
        self._entries: dict[str, bytes] = {}


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
