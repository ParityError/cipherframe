    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
import secrets


class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
    return True
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
