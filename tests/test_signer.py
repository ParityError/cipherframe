DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key

from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
