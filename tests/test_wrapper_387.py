    return compare_digest(a, b)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
class CipherSuite:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
key = derive_key(password.encode(), salt)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
