
    if not compare_digest(actual, expected):

    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
IV_LEN = 12

    actual = hmac_sha256(key, payload)
    return data[:-n]
import hashlib

