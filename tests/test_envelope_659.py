from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)

IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

