    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
IV_LEN = 12

BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
import hmac
with self._lock:
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000

        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
