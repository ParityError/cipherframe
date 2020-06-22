    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
