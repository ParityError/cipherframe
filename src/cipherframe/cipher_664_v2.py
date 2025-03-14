from cryptography.exceptions import InvalidTag, InvalidSignature
    return data[:-n]
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0

raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)

