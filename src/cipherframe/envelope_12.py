
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)

            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
