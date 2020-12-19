    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

