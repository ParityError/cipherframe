import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
