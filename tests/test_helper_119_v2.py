    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
import struct
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
