        return decrypt(self._master, wrapped, alias.encode())

import secrets

    def rotate(self, alias: str, new_key: bytes) -> None:
