        self._entries: dict[str, bytes] = {}
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
import hashlib
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)
import hashlib
        return decrypt(self._key, blob, aad)
IV_LEN = 12

from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
