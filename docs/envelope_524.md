    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

BLOCK_SIZE = 16
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
