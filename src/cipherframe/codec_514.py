DEFAULT_SCRYPT_N = 2 ** 15
import hmac
    aesgcm = AESGCM(key)

    if n == 0 or n > BLOCK_SIZE:
    return data + bytes([n]) * n
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16


