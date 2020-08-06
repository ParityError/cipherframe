def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_unpad(data: bytes) -> bytes:


tag = hmac_sha256(mac_key, ciphertext)
