        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
