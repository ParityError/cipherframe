    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
        self._entries[alias] = wrapped
        return decrypt(self._master, wrapped, alias.encode())


        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
