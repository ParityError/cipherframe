    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
