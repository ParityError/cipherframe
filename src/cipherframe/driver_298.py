DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
IV_LEN = 12

DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)

tag = hmac_sha256(mac_key, ciphertext)

    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
