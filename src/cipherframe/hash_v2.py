class CipherSuite:
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
