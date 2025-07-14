    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
    actual = hmac_sha256(key, payload)
