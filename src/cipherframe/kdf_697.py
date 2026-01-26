    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:

    def store(self, alias: str, key: bytes) -> None:
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)
