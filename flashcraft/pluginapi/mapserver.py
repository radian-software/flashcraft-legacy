import abc

from flashcraft.pluginapi.common import PluginConfigSchema


class MapserverPlugin(abc.ABC):
    def __init__(self):
        pass

    @abc.abstractmethod
    def query_config_schema(self) -> PluginConfigSchema:
        return PluginConfigSchema()

    @abc.abstractmethod
    def start_mapserver(self):
        raise NotImplementedError
