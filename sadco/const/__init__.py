from enum import Enum


class _StrEnum(str, Enum):
    def __str__(self) -> str:
        return str(self.value)


class SurveyType(_StrEnum):
    """Survey Types."""
    HYDRO = 'hydro'
    CURRENTS = 'currents'
    WEATHER = 'weather'
    WAVES = 'waves'
    ECHOSOUNDING = 'echo-sounding'
    UTR = 'utr'
    VOS = 'vos'
    UNKNOWN = 'unknown'


class DataType(_StrEnum):
    """Data Types."""
    WATER = 'water'
    WATERCHEMISTRY = 'water_chemistry'
    WATERPOLLUTION = 'water_pollution'
    WATERNUTRIENTS = 'water_nutrients'
    WATERCURRENTS = 'water_currents'
    SEDIMENT = 'sediment'
    SEDIMENTCHEMISTRY = 'sediment_chemistry'
    SEDIMENTPOLLUTION = 'sediment_pollution'
    WATERNUTRIENTSANDCHEMISTRY = 'water_nutrients_and_chemistry'
    WEATHER = 'weather'
    CURRENTS = 'currents'


class SADCOScope(_StrEnum):
    """Auth Scopes."""
    SURVEYS_READ = 'sadco.surveys:read'
    HYDRO_READ = 'sadco.hydro:read'
    CURRENTS_READ = 'sadco.currents:read'
    WEATHER_READ = 'sadco.weather:read'
    WAVES_READ = 'sadco.waves:read'
    ECHO_SOUNDING_READ = 'sadco.echo-sounding:read'
    UTR_READ = 'sadco.utr:read'
    VOS_READ = 'sadco.vos:read'
    UNKNOWN_READ = 'sadco.unknown:read'
    HYDRO_DOWNLOAD = 'sadco.hydro:download'
    CURRENTS_DOWNLOAD = 'sadco.currents:download'
    WEATHER_DOWNLOAD = 'sadco.weather:download'
    WAVES_DOWNLOAD = 'sadco.waves:download'
    UTR_DOWNLOAD = 'sadco.utr:download'
    VOS_DOWNLOAD = 'sadco.vos:download'
    DOWNLOAD_READ = 'sadco.download:read'
    DOWNLOAD_ADMIN = 'sadco.download:admin'


class SADCORole(_StrEnum):
    """User Roles"""
    SADCO_USER = 'SADCO.User'
    SADCO_ADMIN = 'SADCO.Admin'
