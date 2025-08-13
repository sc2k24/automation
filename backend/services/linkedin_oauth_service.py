import yaml
import os

# Path to config.yaml
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../config/config.yaml")

def save_tokens_to_yaml(access_token, refresh_token=None):
    """
    Save LinkedIn access and refresh tokens to config.yaml.
    """
    # Load current config
    with open(CONFIG_PATH, "r") as f:
        config = yaml.safe_load(f)

    # Update LinkedIn section
    config["linkedin"]["access_token"] = access_token
    if refresh_token:
        config["linkedin"]["refresh_token"] = refresh_token

    # Save back to file
    with open(CONFIG_PATH, "w") as f:
        yaml.safe_dump(config, f)
