
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return True
import hashlib
TAG_LEN = 16

    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
class CipherSuite:
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
