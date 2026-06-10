# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Copyright (C) 2022-2023 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0

import json
import os
from configparser import ConfigParser


DEFAULT_CONFIG = {
    "language": "english",
    "useragent_List": "Useragents/Useragent.txt",
}


class Translation:

    @staticmethod
    def _read_config():
        Config_file = "Configuration/Configuration.ini"
        Parser = ConfigParser()
        Parser.read(Config_file)
        if not Parser.has_section("Settings"):
            return DEFAULT_CONFIG.copy()
        settings = Parser["Settings"]
        return {
            "language": settings.get("language", DEFAULT_CONFIG["language"]).strip().lower() or DEFAULT_CONFIG["language"],
            "useragent_List": settings.get("useragent_List", DEFAULT_CONFIG["useragent_List"]),
        }

    @staticmethod
    def Get_Language():
        settings = Translation._read_config()
        Lang = settings["language"]
        filename = "Lang/{}.json".format(Lang)
        if os.path.isfile(filename):
            filename = filename
        else:
            filename = "Lang/english.json"
        return filename

    @staticmethod
    def Translate_Language(filename, List, Row, SubRow):
        reader = open(filename, )
        parser = json.loads(reader.read())
        try:
            if List == "Configuration" or List == "Username" or List == "Website" or List == "Report":
                Phrase = parser[List][0][Row][SubRow]
            else:
                Phrase = parser[List][Row]
            return Phrase
        except Exception as e:
            filename = "Lang/english.json"
            reader = open(filename, )
            parser = json.loads(reader.read())
            if List == "Configuration" or List == "Username" or List == "Website" or List == "Report":
                Phrase = parser[List][0][Row][SubRow]
            else:
                Phrase = parser[List][Row]
            return Phrase
    
    @staticmethod
    def Get_Language2():
        settings = Translation._read_config()
        Lang = settings["language"]
        filename = "Lang/{}.json".format(Lang)
        if os.path.isfile(filename):
            Lang = Lang.upper()
            if Lang == "FRENCH":
                Lang = Lang + " "
        else:
            Lang = "ENGLISH"
        return Lang