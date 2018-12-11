from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
