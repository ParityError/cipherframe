    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
class KeyStore:
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
