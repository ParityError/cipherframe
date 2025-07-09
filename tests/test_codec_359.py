
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')

