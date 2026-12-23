from enum import Enum
from typing import Literal, Optional

from pydantic import AnyHttpUrl, constr

from odp.config import BaseConfig
from odp.config.mixins import AppConfigMixin, DBConfigMixin


class ServerEnv(str, Enum):
    """Deployment environment."""
    DEVELOPMENT = 'development'
    TESTING = 'testing'
    STAGING = 'staging'
    PRODUCTION = 'production'


class LogLevel(str, Enum):
    """Logging detail level."""
    CRITICAL = 'critical'
    ERROR = 'error'
    WARNING = 'warning'
    INFO = 'info'
    DEBUG = 'debug'


class ODPDBConfig(BaseConfig, DBConfigMixin):
    class Config:
        env_prefix = 'ODP_DB_'


class ODPAPIConfig(BaseConfig):
    class Config:
        env_prefix = 'ODP_API_'

    # URL path prefix at which the API is mounted, e.g. `/api`
    PATH_PREFIX: constr(regex=r'^(/\w+)*$') = ''

    # JSON-encoded list of allowed CORS origins; `["*"]` to allow any origin
    ALLOW_ORIGINS: list[Literal['*'] | AnyHttpUrl] = []

    # Directory for staging incoming dataset upload chunks
    UPLOAD_STAGING_DIR: str = 'temp_uploads/staging'

    # Directory for assembled dataset files shared with the external queue worker
    DATASET_STORAGE_DIR: str = 'temp_uploads/datasets'

    # TTL in seconds for Redis chunked upload sessions (default: 24 hours)
    UPLOAD_SESSION_TTL: int = 86400

    # Base URL for the external dataset upload queuing system API
    QUEUE_API_URL: Optional[AnyHttpUrl] = None


class ODPAdminConfig(BaseConfig, AppConfigMixin):
    class Config:
        env_prefix = 'ODP_ADMIN_'


class ODPWebConfig(BaseConfig, AppConfigMixin):
    class Config:
        env_prefix = 'ODP_WEB_'

    THREDDS_URL: AnyHttpUrl  # proxy URL for the THREDDS server
    PUBLIC_API_URL: Optional[AnyHttpUrl] = None  # browser-facing ODP API URL


class ODPIdentityConfig(BaseConfig):
    class Config:
        env_prefix = 'ODP_IDENTITY_'

    FLASK_SECRET: str  # Flask secret key
    NCCRD_CLIENT_ID: str = None # OAuth2 client ID that will trigger NCCRD UI branding
    SADCO_CLIENT_ID: str = None # OAuth2 client ID that will trigger SADCO UI branding


class ODPMailConfig(BaseConfig):
    class Config:
        env_prefix = 'ODP_MAIL_'

    HOST: str  # mail server IP / hostname
    PORT: int = 25  # mail server port
    TLS: bool = False  # use TLS
    USERNAME: str = None  # sending account username
    PASSWORD: str = None  # sending account password


class ODPConfig(BaseConfig):
    class Config:
        env_prefix = 'ODP_'

    ENV: ServerEnv  # deployment environment
    LOG: LogLevel = 'info'  # logging detail level
    API_URL: AnyHttpUrl = None  # ODP API URL
    PUBLIC_API_URL: Optional[AnyHttpUrl] = None  # browser-facing ODP API URL
    ADMIN_URL: AnyHttpUrl = None  # ODP Admin URL

    _subconfig = {
        'API': ODPAPIConfig,
        'DB': ODPDBConfig,
        'ADMIN': ODPAdminConfig,
        'WEB': ODPWebConfig,
        'IDENTITY': ODPIdentityConfig,
        'MAIL': ODPMailConfig,
    }
