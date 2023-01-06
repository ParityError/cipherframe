from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
        self._master = master_key
key = derive_key(password.encode(), salt)
