
class KeyStore:
    def __init__(self, key: bytes):

        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
