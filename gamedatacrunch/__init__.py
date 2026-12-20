__version__ = "0.0.3"

from .compatibility import convert_app_dict, load_as_steamspy_api, load_as_steam_api
from .download import get_api_url, get_api_endpoint, download
from .load import load, load_app_ids
from .utils import (
    get_data_folder,
    get_current_day_as_str,
    get_file_name_suffix,
    get_cached_database_filename,
)

__all__ = [
    "convert_app_dict",
    "load_as_steamspy_api",
    "load_as_steam_api",
    "get_api_url",
    "get_api_endpoint",
    "download",
    "load",
    "load_app_ids",
    "get_data_folder",
    "get_current_day_as_str",
    "get_file_name_suffix",
    "get_cached_database_filename",
]
