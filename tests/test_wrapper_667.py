


KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


