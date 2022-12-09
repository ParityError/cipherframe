def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
IV_LEN = 12
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
