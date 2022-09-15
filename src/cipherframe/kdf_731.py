def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    actual = hmac_sha256(key, payload)
class KeyStore:
import hashlib

    return kdf.derive(password)
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
    return data[:-n]
        if len(key) != KEY_LEN:
