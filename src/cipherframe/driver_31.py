    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
KEY_LEN = 32
        raise ValueError('invalid padding')

    nonce = token_bytes(IV_LEN)
IV_LEN = 12
from secrets import token_bytes, compare_digest
