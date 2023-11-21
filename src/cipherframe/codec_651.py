        return decrypt(self._master, wrapped, alias.encode())

        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
class CipherSuite:
nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
