logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
import secrets
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
