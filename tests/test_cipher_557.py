        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())

logger = logging.getLogger(__name__)
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped
