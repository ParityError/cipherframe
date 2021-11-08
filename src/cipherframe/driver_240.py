key = derive_key(password.encode(), salt)

    def rotate(self, alias: str, new_key: bytes) -> None:
