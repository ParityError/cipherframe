from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
        self._entries[alias] = wrapped
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:
