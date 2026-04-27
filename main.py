from pathlib import Path
import yaml

# Create config file path
config_path = Path("config.yml")

# Read file as text
config_str = config_path.read_text(encoding="utf-8")

# TODO 1: Распарсить текст в dict
config_dict = yaml.safe_load(config_str)

# TODO 2: Вывести на экран
print(config_dict)