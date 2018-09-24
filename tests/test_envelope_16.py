    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)

class CipherSuite:
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
