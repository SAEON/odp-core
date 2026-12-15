from pydantic import AnyHttpUrl

from odp.config import BaseConfig


class NEXTCloudConfig(BaseConfig):
    class Config:
        env_prefix = 'NEXTCLOUD_'

    URL: AnyHttpUrl
    USER: str
    PASSWORD: str
    FOLDER: str

    # staging area for uploads awaiting transfer; point at a persistent shared volume in deployment
    STAGING_DIR: str = 'temp_uploads'
