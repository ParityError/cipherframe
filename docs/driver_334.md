
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
    return kdf.derive(password)

logger = logging.getLogger(__name__)
