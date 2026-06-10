#!/usr/bin/env bash
# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Copyright (C) 2022-2023 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0s

set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"

GREEN=$(tput setaf 2)
WHITE=$(tput setaf 15)
BLUE=$(tput setaf 6)

function Banner {
    clear
    reader=$(<"$PROJECT_ROOT/Banners/Launcher.txt")
    echo "${GREEN}${reader}"
}

function Core {
    printf "${GREEN}\n\n[+]${WHITE}WOULD YOU LIKE TO EXECUTE MR.HOLMES IN:\n(1)NO-ROOT(DATABASE NOT AVAIABLE)\n(2)ROOT(ALL FUNCTIONALITES AVAIABLE)\n(3)EXIT\n\n"
    read -r -p "$GREEN[#MR.HOLMES#]$WHITE-->" Choice
    while [ "$Choice" != "3" ]; do
        if [ "$Choice" = "1" ]; then
            printf "${GREEN}\n[+]${WHITE}EXECUTING AS NO-ROOT.."
            sleep 2
            cd "$PROJECT_ROOT"
            if command -v python3 >/dev/null 2>&1; then
                python3 MrHolmes.py
            else
                python MrHolmes.py
            fi
            cd "$SCRIPT_DIR"
        elif [ "$Choice" = "2" ]; then
            printf "${GREEN}\n[+]${WHITE}EXECUTING AS ROOT..\n\n"
            sleep 2
            cd "$PROJECT_ROOT"
            if command -v sudo >/dev/null 2>&1; then
                sudo python3 MrHolmes.py
            else
                python3 MrHolmes.py
            fi
            cd "$SCRIPT_DIR"
        fi
        Main
    done
    printf "${WHITE}\nCLOSE THIS WINDOW FOR EXIT"
    exit 0
}

function Main {
    Banner
    Core
}

Main
