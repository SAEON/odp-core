from dataclasses import dataclass, field
from typing import Optional, Set

import requests
from authlib.jose import JoseError, JsonWebKey, JsonWebToken, KeySet

from odp.config import config

_jwt = JsonWebToken(['RS256', 'HS256'])
_jwks_cache: dict[str, KeySet] = {}


class TokenVerificationError(Exception):
    """Raised when a Bearer JWT cannot be decoded or fails validation."""


class AuthServiceUnavailableError(Exception):
    """Raised when the Keycloak JWKS endpoint cannot be reached."""


@dataclass
class Authorized:
    """Represents a verified and authorized caller (human user or service account)."""
    client_id: str
    user_id: Optional[str]
    user_name: Optional[str] = None
    scopes: Set[str] = field(default_factory=set)


def get_jwks(auth_url: Optional[str] = None, force_refresh: bool = False) -> KeySet:
    """Fetch and cache the public JWKS key set from the Keycloak realm."""
    resolved_url = (auth_url or str(config.AUTH.URL)).rstrip('/')
    if resolved_url not in _jwks_cache or force_refresh:
        try:
            resp = requests.get(f'{resolved_url}/protocol/openid-connect/certs', timeout=10.0)
            resp.raise_for_status()
            _jwks_cache[resolved_url] = JsonWebKey.import_key_set(resp.json())
        except requests.RequestException as e:
            raise AuthServiceUnavailableError('Authentication service unavailable') from e
    return _jwks_cache[resolved_url]


def decode_and_verify_token(access_token: str, auth_url: Optional[str] = None) -> dict:
    """Verify a Bearer JWT against the Keycloak JWKS and validate its claims."""
    try:
        try:
            claims = _jwt.decode(access_token, get_jwks(auth_url, force_refresh=False))
        except (JoseError, ValueError, KeyError):
            # Key rotation fallback: refresh JWKS once and retry
            claims = _jwt.decode(access_token, get_jwks(auth_url, force_refresh=True))
        claims.validate()
        return dict(claims)
    except AuthServiceUnavailableError:
        raise
    except Exception as e:
        raise TokenVerificationError('Invalid or expired access token') from e


def resolve_authorized(claims: dict) -> Authorized:
    """Extract effective scopes, client_id, user_id, and user_name from verified JWT claims."""
    token_roles = set(claims.get('roles') or claims.get('realm_access', {}).get('roles') or [])
    token_scopes = set(str(claims.get('scope', '')).split())
    if token_roles and token_scopes:
        effective_scopes = token_roles & token_scopes
    else:
        effective_scopes = token_roles | token_scopes

    is_service_account = (
        'client_id' in claims
        or str(claims.get('preferred_username', '')).startswith('service-account-')
        or claims.get('sub') == claims.get('azp')
    )
    client_id = claims.get('client_id') or claims.get('azp') or ''

    if is_service_account:
        return Authorized(
            client_id=client_id,
            user_id=None,
            user_name=None,
            scopes=effective_scopes,
        )

    return Authorized(
        client_id=client_id,
        user_id=claims.get('sub'),
        user_name=claims.get('name') or claims.get('email'),
        scopes=effective_scopes,
    )

