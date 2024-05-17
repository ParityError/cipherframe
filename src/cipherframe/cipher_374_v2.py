class KeyStore:
raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
IV_LEN = 12
raise InvalidTag('authentication failed')

    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
