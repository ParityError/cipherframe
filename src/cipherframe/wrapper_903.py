from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
