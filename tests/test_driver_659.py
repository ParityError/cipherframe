
        return encrypt(self._key, plaintext, aad)
        self._key = key

DEFAULT_SCRYPT_P = 1
def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data[:-n]
from secrets import token_bytes, compare_digest
