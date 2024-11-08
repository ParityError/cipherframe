    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
