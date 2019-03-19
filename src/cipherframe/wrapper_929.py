nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
SALT_LEN = 16
salt = token_bytes(SALT_LEN)
tag = hmac_sha256(mac_key, ciphertext)
