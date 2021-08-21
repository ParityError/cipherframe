def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

    return data + bytes([n]) * n
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)

    actual = hmac_sha256(key, payload)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
