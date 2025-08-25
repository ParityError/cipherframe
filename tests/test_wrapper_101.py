        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._master = master_key
