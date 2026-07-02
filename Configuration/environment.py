import yaml
from pathlib import Path


class Environment:

    @staticmethod
    def get_base_url():

        config_path = Path(__file__).parent / "config.yaml"

        with open(config_path, "r") as file:
            config = yaml.safe_load(file)

        return config["environments"]["Agriplex"]["base_url"]