from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return data[:-n]
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)

        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
