def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
