DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
IV_LEN = 12
