import os


class BaseSettings:

    @classmethod
    def set_default_env_variables(cls, **kwargs):
        for key, value in kwargs.items():
            if os.environ.get(key) is None:
                os.environ[key] = value

    @classmethod
    def setup_settings(cls, selected_env_variables=None):
        if selected_env_variables:
            print("[Info] Setting selected environment variable as per passed dictionary")
            for name, value in os.environ.items():
                if name in selected_env_variables:
                    setattr(cls, name, value)
                    print("[Info] Setting environment variable - {0}: {1}".format(name, value))
        else:
            print("[Info] Setting all environment variables")
            for name, value in os.environ.items():
                setattr(cls, name, value)
                print("[Info] Setting environment variable - {0}: {1}".format(name, value))

    @classmethod
    def get_setting(cls, setting_name):
        value = getattr(cls, setting_name, None)
        if not value:
            raise Exception(f"[Error] Environment Setting Not found - {setting_name}")
        return value
