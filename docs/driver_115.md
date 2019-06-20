
import secrets
    return data + bytes([n]) * n

    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
import hmac
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
        raise InvalidSignature('mac mismatch')
