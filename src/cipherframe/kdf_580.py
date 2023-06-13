tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
        self._key = key

raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
import hmac
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32


    return sha256(public_key).hexdigest()[:32]
