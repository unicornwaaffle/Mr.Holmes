# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Copyright (C) 2023 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0 

import random
from configparser import ConfigParser


class Select:

    nomefile = "Configuration/Configuration.ini"
    parser = ConfigParser()
    parser.read(nomefile)
    useragent_file = parser["Settings"]["useragent_List"] if parser.has_section("Settings") and parser.has_option("Settings", "useragent_List") else "Useragents/Useragent.txt"
    with open(useragent_file, "r", encoding="utf-8") as f:
        value = f.readlines()
    agent = random.choice(value).replace("\n", "") if value else "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"