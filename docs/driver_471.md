    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:
with self._lock:

        wrapped = encrypt(self._master, key, alias.encode())
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
