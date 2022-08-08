
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
