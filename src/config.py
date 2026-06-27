import sys
import tomllib
from pathlib import Path

DEFAULT_CONFIG = {
    "default_branches": ["master", "main", "develop"],
    "output": {
        "format": "sparse",
    },
    "colors": {
        "active_marker": "#ff79c6",
        "system_groups": {
            "main": "#50fa7b",
            "other": "#f1fa8c",
        },
        "user_groups": {
            "feat": "#8be9fd",
            "fix": "#ff5555",
            "docs": "#bd93f9",
        },
    },
}


def load_config() -> dict:
    exe_dir = (
        Path(sys.executable).parent
        if getattr(sys, "frozen", False)
        else Path(__file__).parent
    )
    config_path = exe_dir / "config.toml"

    if config_path.exists():
        try:
            with open(config_path, "rb") as f:
                user_config = tomllib.load(f)

                config = DEFAULT_CONFIG.copy()
                config["default_branches"] = user_config.get(
                    "default_branches", config["default_branches"]
                )

                user_output = user_config.get("output", {})
                config["output"]["format"] = user_output.get(
                    "format", config["output"]["format"]
                )

                user_colors = user_config.get("colors", {})
                config["colors"]["active_marker"] = user_colors.get(
                    "active_marker", config["colors"]["active_marker"]
                )

                config["colors"]["system_groups"] = {
                    **config["colors"]["system_groups"],
                    **user_colors.get("system_groups", {}),
                }

                config["colors"]["user_groups"] = {
                    **config["colors"]["user_groups"],
                    **user_colors.get("user_groups", {}),
                }

                return config
        except Exception:
            from rich import print

            print(
                "[bold red]Warning: Error reading config.toml. Using default settings.[/bold red]"
            )

    return DEFAULT_CONFIG
