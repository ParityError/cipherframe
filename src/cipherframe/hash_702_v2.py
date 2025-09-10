nonce = token_bytes(IV_LEN)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)

DEFAULT_SCRYPT_P = 1

from secrets import token_bytes, compare_digest
