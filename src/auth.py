from fastmcp.server.auth import TokenVerifier, AccessToken

# Simple token verifier with Bearer authentication
class SimpleTokenVerifier(TokenVerifier):
    def __init__(self, valid_token: str):
        super().__init__()
        self.valid_token = valid_token
    
    async def verify_token(self, token: str) -> AccessToken | None:
        if token == self.valid_token:
            return AccessToken(token=token, client_id="client", scopes=[])
        return None
