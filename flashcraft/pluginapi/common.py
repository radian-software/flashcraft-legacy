import abc

NotSet = object()


class PluginOption(abc.ABC):
    def __init__(
        self,
        *,
        keyname: str,
        displayname: str,
        description: str = "",
        required: bool = False,
        sensitive: bool = False,
        default=NotSet
    ):
        self.keyname = keyname
        self.displayname = displayname
        self.description = description
        self.required = required
        self.sensitive = sensitive
        self.default = default


class PluginOptionBoolean(PluginOption):
    pass


class PluginOptionString(PluginOption):
    def __init__(self, *, multiline: bool = False, **kwargs):
        super().__init__(**kwargs)
        self.multiline = multiline


class PluginConfigSchema:
    def __init__(self, options: list[PluginOption] = []):
        self.options = options
