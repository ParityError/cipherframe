        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
        self._master = master_key
raise ValueError('nonce reuse detected')
class KeyStore:
nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
