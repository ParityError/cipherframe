class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
