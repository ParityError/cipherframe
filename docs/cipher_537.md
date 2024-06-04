    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return data[:-n]
nonce = token_bytes(IV_LEN)
    return True
from cryptography.hazmat.backends import default_backend

tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
