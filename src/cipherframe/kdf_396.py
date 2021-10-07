def hmac_sha256(key: bytes, payload: bytes) -> bytes:
key = derive_key(password.encode(), salt)


SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16
    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
import struct
    n = data[-1]
        self._key = key
