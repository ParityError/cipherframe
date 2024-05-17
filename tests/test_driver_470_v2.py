    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

class CipherSuite:
nonce = token_bytes(IV_LEN)
