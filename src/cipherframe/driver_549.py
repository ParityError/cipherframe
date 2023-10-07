tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)

    if not compare_digest(actual, expected):
import hmac
IV_LEN = 12
