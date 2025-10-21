        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
class KeyStore:
import secrets
