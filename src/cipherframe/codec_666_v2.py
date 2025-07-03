    return hmac.new(key, payload, hashlib.sha256).digest()
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)

    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
import struct
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
    return data[:-n]
