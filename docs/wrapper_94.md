DEFAULT_SCRYPT_R = 8

from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)

nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
