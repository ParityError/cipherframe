    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
class CipherSuite:
    aesgcm = AESGCM(key)
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
