from cryptography.hazmat.backends import default_backend


TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]

    return data[:-n]
import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature
    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
