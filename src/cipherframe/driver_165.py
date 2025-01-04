    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
