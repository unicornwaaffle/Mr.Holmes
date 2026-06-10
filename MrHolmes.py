8#!/usr/bin/python3
# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Copyright (C) 2021-2023 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0

import os
import random
import urllib.request
from Core.Support import Menu
from Core.Support import Font
from Core.Support import Language

_original_urlopen = urllib.request.urlopen


def _browser_user_agent():
    useragent_file = os.path.join('Useragents', 'Useragent.txt')
    if os.path.isfile(useragent_file):
        with open(useragent_file, 'r', encoding='utf-8') as handle:
            candidates = [line.strip() for line in handle if line.strip()]
        if candidates:
            return random.choice(candidates)
    return 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'


def _patched_urlopen(url, data=None, timeout=None, *args, **kwargs):
    headers = {'User-Agent': _browser_user_agent()}

    if isinstance(url, urllib.request.Request):
        request = urllib.request.Request(
            url.full_url,
            data=url.data,
            headers={**dict(url.header_items()), **headers},
            method=url.get_method(),
        )
        return _original_urlopen(request, timeout=timeout, *args, **kwargs)

    request = urllib.request.Request(url, data=data, headers=headers)
    return _original_urlopen(request, timeout=timeout, *args, **kwargs)


urllib.request.urlopen = _patched_urlopen

filename = Language.Translation.Get_Language()
filename

class Main:

    @staticmethod
    def Controll_Display():
        Interface_file = "Display/Display.txt"
        conf = "Desktop"
        if os.path.isfile(Interface_file):
            with open(Interface_file, "r", encoding="utf-8", newline=None) as d:
                conf = d.read().strip("\n")
            if conf not in ("Desktop", "Mobile"):
                print(Font.Color.RED + "[!]" + Font.Color.WHITE + Language.Translation.Translate_Language(filename, "Default", "DisplayError", "None"))
                conf = "Desktop"
        else:
            print(Font.Color.RED + "[!]" + Font.Color.WHITE + Language.Translation.Translate_Language(filename, "Default", "NoDisplay", "None").format(Interface_file))
            conf = "Desktop"
        return conf

    def Menu(Mode):
        Menu.Main.main(Mode)

if __name__ == "__main__":
    Mode = Main.Controll_Display()
    Mode
    try:
       Main.Menu(Mode)
    except KeyboardInterrupt:
        print(Font.Color.RED + "\n\n[!]" + Font.Color.WHITE + Language.Translation.Translate_Language(filename, "Default", "KeyC", "None"))
        exit()
    except ModuleNotFoundError as Error:
        print(Font.Color.RED + "\n\n[!]" + Font.Color.WHITE + Language.Translation.Translate_Language(filename, "Default", "Internal", "None").format(str(Error)))
        exit()
