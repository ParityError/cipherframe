    return data[:-n]
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self._key = key
nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
