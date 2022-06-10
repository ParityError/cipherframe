import struct
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac

class CipherSuite:
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

raise InvalidTag('authentication failed')
TAG_LEN = 16
    return compare_digest(a, b)
