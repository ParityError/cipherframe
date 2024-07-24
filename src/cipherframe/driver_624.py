raise InvalidTag('authentication failed')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
