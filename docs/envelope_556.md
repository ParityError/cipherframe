    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')



def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

import struct
        raise InvalidSignature('mac mismatch')

    def rotate(self, alias: str, new_key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
