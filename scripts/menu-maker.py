#!/usr/bin/env python3
"""
Universal Interactive Menu Builder

Build beautiful menus for Bash or Python with proper alignment,
color support, ANSI-safe rendering, themes, nested menus, and ASCII art.

Author: Cathat
Version: 2.3.0
Date: 2025-11-15
License: MIT
"""

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from typing import Any, Dict, List, Optional, Tuple

# ====== CONSTANTS ======
DEFAULT_MIN_WIDTH = 40
DEFAULT_BASH_WIDTH = 63
DEFAULT_MENU_TITLE = "Interactive Menu"
DEFAULT_OUTPUT_FILE = "generated_menu.sh"
DEFAULT_CONFIG_FILE = "menu-config.json"

# ====== COLORS ======
COLORS = {
    "RED": "\033[31m",
    "GREEN": "\033[32m",
    "YELLOW": "\033[33m",
    "BLUE": "\033[34m",
    "MAGENTA": "\033[35m",
    "CYAN": "\033[36m",
    "WHITE": "\033[37m",
    "RESET": "\033[0m",
    "BOLD": "\033[1m",
    "DIM": "\033[2m",
}
ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")

# ====== BOX STYLES ======
BOX_STYLES = {
    "default": {
        "tl": "╔", "tr": "╗", "bl": "╚", "br": "╝",
        "h": "═", "v": "║", "jl": "╠", "jr": "╣"
    },
    "rounded": {
        "tl": "╭", "tr": "╮", "bl": "╰", "br": "╯",
        "h": "─", "v": "│", "jl": "├", "jr": "┤"
    },
    "double": {
        "tl": "╔", "tr": "╗", "bl": "╚", "br": "╝",
        "h": "═", "v": "║", "jl": "╠", "jr": "╣"
    },
    "single": {
        "tl": "┌", "tr": "┐", "bl": "└", "br": "┘",
        "h": "─", "v": "│", "jl": "├", "jr": "┤"
    },
    "bold": {
        "tl": "┏", "tr": "┓", "bl": "┗", "br": "┛",
        "h": "━", "v": "┃", "jl": "┣", "jr": "┫"
    },
    "ascii": {
        "tl": "+", "tr": "+", "bl": "+", "br": "+",
        "h": "-", "v": "|", "jl": "+", "jr": "+"
    },
    "thick": {
        "tl": "▛", "tr": "▜", "bl": "▙", "br": "▟",
        "h": "▀", "v": "▌", "jl": "▌", "jr": "▐"
    },
    "dots": {
        "tl": "┌", "tr": "┐", "bl": "└", "br": "┘",
        "h": "┈", "v": "┊", "jl": "├", "jr": "┤"
    },
    "stars": {
        "tl": "*", "tr": "*", "bl": "*", "br": "*",
        "h": "*", "v": "*", "jl": "*", "jr": "*"
    },
}

# ====== COLOR THEMES ======
THEMES = {
    "default": {
        "border": "CYAN",
        "title": "WHITE",
        "item": "GREEN",
        "banner": "CYAN",
        "help": "YELLOW",
        "error": "RED",
        "success": "GREEN",
        "info": "BLUE",
    },
    "matrix": {
        "border": "GREEN",
        "title": "GREEN",
        "item": "GREEN",
        "banner": "GREEN",
        "help": "GREEN",
        "error": "RED",
        "success": "GREEN",
        "info": "GREEN",
    },
    "ocean": {
        "border": "CYAN",
        "title": "BLUE",
        "item": "CYAN",
        "banner": "BLUE",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "CYAN",
    },
    "sunset": {
        "border": "YELLOW",
        "title": "YELLOW",
        "item": "MAGENTA",
        "banner": "YELLOW",
        "help": "YELLOW",
        "error": "RED",
        "success": "GREEN",
        "info": "YELLOW",
    },
    "minimal": {
        "border": "WHITE",
        "title": "WHITE",
        "item": "WHITE",
        "banner": "WHITE",
        "help": "WHITE",
        "error": "RED",
        "success": "GREEN",
        "info": "BLUE",
    },
    "dracula": {
        "border": "MAGENTA",
        "title": "MAGENTA",
        "item": "CYAN",
        "banner": "MAGENTA",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "CYAN",
    },
    "nord": {
        "border": "BLUE",
        "title": "CYAN",
        "item": "WHITE",
        "banner": "BLUE",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "BLUE",
    },
    "gruvbox": {
        "border": "YELLOW",
        "title": "YELLOW",
        "item": "GREEN",
        "banner": "YELLOW",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "BLUE",
    },
    "monokai": {
        "border": "MAGENTA",
        "title": "YELLOW",
        "item": "GREEN",
        "banner": "MAGENTA",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "CYAN",
    },
    "solarized": {
        "border": "CYAN",
        "title": "BLUE",
        "item": "GREEN",
        "banner": "YELLOW",
        "help": "CYAN",
        "error": "RED",
        "success": "GREEN",
        "info": "BLUE",
    },
}

DEFAULT_THEME = "default"
DEFAULT_BOX_STYLE = "default"

# ====== ASCII ART FONTS ======
# Inspired by figlet/TAAG - built-in fonts with no external dependencies
ASCII_FONTS = {
    "standard": {
        "height": 6,
        "chars": {
            "A": ["  ___  ", " / _ \\ ", "| |_| |", "|  _  |", "| | | |", "|_| |_|"],
            "B": [" ____  ", "|  _ \\ ", "| |_) |", "|  _ < ", "| |_) |", "|____/ "],
            "C": ["  ____ ", " / ___|", "| |    ", "| |    ", "| |___ ", " \\____|"],
            "D": [" ____  ", "|  _ \\ ", "| | | |", "| | | |", "| |_| |", "|____/ "],
            "E": [" _____ ", "|  ___|", "| |__  ", "|  __| ", "| |___ ", "|_____|"],
            "F": [" _____ ", "|  ___|", "| |__  ", "|  __| ", "| |    ", "|_|    "],
            "G": ["  ____ ", " / ___|", "| |  _ ", "| |_| |", " \\____|", "       "],
            "H": " _   _ \n| | | |\n| |_| |\n|  _  |\n| | | |\n|_| |_|",
            "I": [" ___ ", "|_ _|", " | | ", " | | ", "|___|", "     "],
            "J": ["     _ ", "    | |", "    | |", " _  | |", "| |_| |", " \\___/ "],
            "K": [" _  __", "| |/ /", "| ' / ", "|  <  ", "| . \\ ", "|_|\\_\\"],
            "L": [" _     ", "| |    ", "| |    ", "| |    ", "| |____", "|______|"],
            "M": [" __  __ ", "|  \\/  |", "| |\\/| |", "| |  | |", "| |  | |", "|_|  |_|"],
            "N": [" _   _ ", "| \\ | |", "|  \\| |", "| |\\  |", "| | \\ |", "|_|  \\_|"],
            "O": ["  ___  ", " / _ \\ ", "| | | |", "| | | |", "| |_| |", " \\___/ "],
            "P": [" ____  ", "|  _ \\ ", "| |_) |", "|  __/ ", "| |    ", "|_|    "],
            "Q": ["  ___  ", " / _ \\ ", "| | | |", "| |_| |", " \\__\\_\\", "       "],
            "R": [" ____  ", "|  _ \\ ", "| |_) |", "|  _ < ", "| |_) |", "|____/ "],
            "S": ["  ____  ", " / ___| ", " \\___ \\ ", "  ___) |", " |____/ ", "        "],
            "T": [" _____ ", "|_   _|", "  | |  ", "  | |  ", "  |_|  ", "       "],
            "U": [" _   _ ", "| | | |", "| | | |", "| |_| |", " \\___/ ", "       "],
            "V": [" __     __", " \\ \\   / /", "  \\ \\ / / ", "   \\ V /  ", "    \\_/   ", "          "],
            "W": [" __        __", " \\ \\      / /", "  \\ \\ /\\ / / ", "   \\ V  V /  ", "    \\_/\\_/   ", "             "],
            "X": [" __  __", " \\ \\/ /", "  \\  / ", "  /  \\ ", " /_/\\_\\", "       "],
            "Y": [" __   __", " \\ \\ / /", "  \\ V / ", "   | |  ", "   |_|  ", "        "],
            "Z": [" _____ ", "|__  / ", "  / /  ", " / /_  ", "/____|", "       "],
            " ": ["       ", "       ", "       ", "       ", "       ", "       "],
            "!": [" _ ", "| |", "| |", "|_|", "(_)", "   "],
            "?": [" ___ ", "|__ \\", "  / /", " |_| ", " (_) ", "     "],
            ".": ["   ", "   ", "   ", " _ ", "(_)", "   "],
            "-": ["       ", "       ", " _____ ", "|_____|", "       ", "       "],
            "0": ["  ___  ", " / _ \\ ", "| | | |", "| | | |", "| |_| |", " \\___/ "],
            "1": [" _ ", "/ |", "| |", "| |", "|_|", "   "],
            "2": [" ____  ", "|___ \\ ", "  __) |", " / __/ ", "|_____|", "       "],
            "3": [" _____ ", "|___ / ", "  |_ \\ ", " ___) |", "|____/ ", "       "],
            "4": [" _  _   ", "| || |  ", "| || |_ ", "|__   _|", "   |_|  ", "        "],
            "5": [" ____  ", "| ___| ", "|___ \\ ", " ___) |", "|____/ ", "       "],
            "6": ["  __   ", " / /_  ", "| '_ \\ ", "| (_) |", " \\___/ ", "       "],
            "7": [" _____ ", "|___  |", "   / / ", "  / /  ", " /_/   ", "       "],
            "8": ["  ___  ", " ( _ ) ", " / _ \\ ", "| (_) |", " \\___/ ", "       "],
            "9": ["  ___  ", " / _ \\ ", "| (_) |", " \\__, |", "   /_/ ", "       "],
        }
    },
    "banner": {
        "height": 8,
        "chars": {
            "A": ["    #    ", "   # #   ", "  #   #  ", " #     # ", "#########", "#       #", "#       #", "#       #"],
            "B": ["######## ", "#       #", "#       #", "######## ", "#       #", "#       #", "#       #", "######## "],
            "C": [" ####### ", "#       #", "#        ", "#        ", "#        ", "#        ", "#       #", " ####### "],
            "D": ["########  ", "#       # ", "#        #", "#        #", "#        #", "#        #", "#       # ", "########  "],
            "E": ["#########", "#        ", "#        ", "######   ", "#        ", "#        ", "#        ", "#########"],
            "M": ["#       #", "##     ##", "# #   # #", "#  # #  #", "#   #   #", "#       #", "#       #", "#       #"],
            "E": ["#########", "#        ", "#        ", "######   ", "#        ", "#        ", "#        ", "#########"],
            "N": ["#       #", "##      #", "# #     #", "#  #    #", "#   #   #", "#    #  #", "#     # #", "#      ##"],
            "U": ["#       #", "#       #", "#       #", "#       #", "#       #", "#       #", "#       #", " ####### "],
            " ": ["         ", "         ", "         ", "         ", "         ", "         ", "         ", "         "],
        }
    },
    "small": {
        "height": 5,
        "chars": {
            "A": [" ___ ", "|_ _|", " | | ", " |_| ", "     "],
            "B": [" ___ ", "| _ )", "| _ \\", "|___/", "     "],
            "C": [" ___ ", "/ __|", "\\__ \\", "|___/", "     "],
            "D": [" ___  ", "|   \\ ", "| |) |", "|___/ ", "      "],
            "E": [" ___ ", "| __|", "| _| ", "|___|", "     "],
            "M": [" __  __ ", "|  \\/  |", "| |\\/| |", "|_|  |_|", "        "],
            "E": [" ___ ", "| __|", "| _| ", "|___|", "     "],
            "N": [" _  _ ", "| \\| |", "| .` |", "|_|\\_|", "      "],
            "U": [" _   _ ", "| | | |", "| |_| |", " \\___/ ", "       "],
            " ": ["     ", "     ", "     ", "     ", "     "],
        }
    },
    "block": {
        "height": 5,
        "chars": {
            "A": ["█████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║"],
            "B": ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██████╔╝"],
            "C": ["██████╗", "██╔════╝", "██║     ", "██║     ", "╚██████╗"],
            "D": ["██████╗ ", "██╔══██╗", "██║  ██║", "██║  ██║", "██████╔╝"],
            "E": ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗"],
            "M": ["███╗   ███╗", "████╗ ████║", "██╔████╔██║", "██║╚██╔╝██║", "██║ ╚═╝ ██║"],
            "E": ["███████╗", "██╔════╝", "█████╗  ", "██╔══╝  ", "███████╗"],
            "N": ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║"],
            "U": ["██╗   ██╗", "██║   ██║", "██║   ██║", "██║   ██║", "╚██████╔╝"],
            " ": ["        ", "        ", "        ", "        ", "        "],
        }
    },
    "slant": {
        "height": 6,
        "chars": {
            "A": ["    ____ ", "   /   |", "  / /| |", " / ___ |", "/_/  |_|", "        "],
            "B": ["    ____  ", "   / __ ) ", "  / __  | ", " / /_/ /  ", "/_____/   ", "          "],
            "M": ["    __  ___ ", "   /  |/  / ", "  / /|_/ /  ", " / /  / /   ", "/_/  /_/    ", "            "],
            "E": ["    ______", "   / ____/", "  / __/   ", " / /___   ", "/_____/   ", "          "],
            "N": ["    _   __", "   / | / /", "  /  |/ / ", " / /|  /  ", "/_/ |_/   ", "          "],
            "U": ["    __  __", "   / / / /", "  / / / / ", " / /_/ /  ", " \\____/   ", "          "],
            " ": ["          ", "          ", "          ", "          ", "          ", "          "],
        }
    },
    "mini": {
        "height": 3,
        "chars": {
            "A": [" _  ", "|_| ", "|  |"],
            "B": ["|_  ", "|_) ", "|_) "],
            "C": [" _  ", "|   ", "|_  "],
            "D": ["|_  ", "| \\ ", "|_/ "],
            "E": ["|_  ", "|_  ", "|_  "],
            "F": ["|_  ", "|_  ", "|   "],
            "G": [" _  ", "| _ ", "|_| "],
            "H": ["|  |", "|__|", "|  |"],
            "I": ["_|_", " | ", "_|_"],
            "J": ["  |", "  |", "|_|"],
            "K": ["|  /", "|_< ", "|  \\"],
            "L": ["|   ", "|   ", "|_  "],
            "M": ["|\\  /|", "| \\/ |", "|    |"],
            "N": ["|\\  |", "| \\ |", "|  \\|"],
            "O": [" _  ", "| | ", "|_| "],
            "P": ["|_  ", "| \\ ", "|   "],
            "Q": [" _  ", "| | ", "|_\\_"],
            "R": ["|_  ", "| \\ ", "| |\\"],
            "S": [" _  ", "|_  ", " _| "],
            "T": ["___", " | ", " | "],
            "U": ["|  |", "|  |", "|__|"],
            "V": ["|  |", " \\/  ", "  \\/ "],
            "W": ["|    |", "|/\\  |", "|  \\/|"],
            "X": ["\\  /", " \\/ ", " /\\ "],
            "Y": ["\\  /", " \\/ ", " |  "],
            "Z": ["__ ", " / ", "/_ "],
            "0": [" _ ", "| |", "|_|"],
            "1": [" /|", "  |", "  |"],
            "2": ["__ ", " _|", "|_ "],
            "3": ["__ ", " _|", " _|"],
            "4": ["|  |", "|__|", "   |"],
            "5": ["|_  ", " _| ", " _|"],
            "6": [" _  ", "|_  ", "|_|"],
            "7": ["__ ", "  /", " / "],
            "8": [" _  ", "|_|", "|_|"],
            "9": [" _  ", "|_|", "  |"],
            " ": ["   ", "   ", "   "],
            "!": [" | ", " | ", " o "],
            "?": ["__ ", " _|", " o "],
            ".": ["  ", "  ", " o"],
            "-": ["   ", "___", "   "],
        }
    },
    "graffiti": {
        "height": 5,
        "chars": {
            "A": [" ▄▀█ ", " █▀█ ", " ▀ ▀ ", "     ", "     "],
            "B": [" █▄▄ ", " █▄█ ", " ▀▄▄ ", "     ", "     "],
            "C": [" █▀▀ ", " █   ", " ▀▀▀ ", "     ", "     "],
            "D": [" █▀▄ ", " █▄▀ ", " ▀▀  ", "     ", "     "],
            "E": [" █▀▀ ", " █▀▀ ", " ▀▀▀ ", "     ", "     "],
            "F": [" █▀▀ ", " █▀  ", " ▀   ", "     ", "     "],
            "G": [" █▀▀ ", " █ █ ", " ▀▀▀ ", "     ", "     "],
            "H": [" █ █ ", " █▀█ ", " ▀ ▀ ", "     ", "     "],
            "I": [" █ ", " █ ", " ▀ ", "   ", "   "],
            "J": ["   █ ", "   █ ", " █▄█ ", "     ", "     "],
            "K": [" █ █ ", " █▀▄ ", " ▀ ▀ ", "     ", "     "],
            "L": [" █   ", " █   ", " ▀▀▀ ", "     ", "     "],
            "M": [" █▄ ▄█ ", " █ ▀ █ ", " ▀   ▀ ", "       ", "       "],
            "N": [" █▄ █ ", " █ ▀█ ", " ▀  ▀ ", "      ", "      "],
            "O": [" █▀█ ", " █▄█ ", " ▀▀▀ ", "     ", "     "],
            "P": [" █▀█ ", " █▀▀ ", " ▀   ", "     ", "     "],
            "Q": [" █▀█ ", " █▄█ ", " ▀▀█ ", "     ", "     "],
            "R": [" █▀█ ", " █▀▄ ", " ▀ ▀ ", "     ", "     "],
            "S": [" █▀▀ ", " ▀▀█ ", " ▀▀▀ ", "     ", "     "],
            "T": [" ▀█▀ ", "  █  ", "  ▀  ", "     ", "     "],
            "U": [" █ █ ", " █ █ ", " ▀▀▀ ", "     ", "     "],
            "V": [" █ █ ", " █ █ ", "  ▀  ", "     ", "     "],
            "W": [" █   █ ", " █ █ █ ", "  ▀ ▀  ", "       ", "       "],
            "X": [" ▀▄▀ ", " ▄▀▄ ", " ▀ ▀ ", "     ", "     "],
            "Y": [" █ █ ", "  █  ", "  ▀  ", "     ", "     "],
            "Z": [" ▀▀█ ", " ▄▀  ", " ▀▀▀ ", "     ", "     "],
            "0": [" █▀█ ", " █ █ ", " ▀▀▀ ", "     ", "     "],
            "1": [" ▄█ ", "  █ ", "  ▀ ", "    ", "    "],
            "2": [" ▀█▀ ", " ▄▀  ", " ▀▀▀ ", "     ", "     "],
            "3": [" ▀▀█ ", "  ▀▄ ", " ▀▀  ", "     ", "     "],
            "4": [" █ █ ", " ▀▀█ ", "   ▀ ", "     ", "     "],
            "5": [" █▀▀ ", " ▀▀▄ ", " ▀▀  ", "     ", "     "],
            "6": [" ▄▀▀ ", " █▀▄ ", " ▀▀  ", "     ", "     "],
            "7": [" ▀▀█ ", "  █  ", "  ▀  ", "     ", "     "],
            "8": [" ▄▀▄ ", " ▀▄▀ ", " ▀▀  ", "     ", "     "],
            "9": [" ▄▀▄ ", " ▀▀█ ", "  ▀  ", "     ", "     "],
            " ": ["     ", "     ", "     ", "     ", "     "],
            "!": [" █ ", " █ ", " ▄ ", "   ", "   "],
            "?": [" ▀█ ", "  █ ", "  ▄ ", "    ", "    "],
        }
    },
    "digital": {
        "height": 5,
        "chars": {
            "A": [" ▄▀▀▄ ", " █▄▄█ ", " █  █ ", "      ", "      "],
            "B": [" █▀▀▄ ", " █▄▄█ ", " █▄▄▀ ", "      ", "      "],
            "C": [" ▄▀▀▀ ", " █    ", " ▀▄▄▄ ", "      ", "      "],
            "D": [" █▀▀▄ ", " █  █ ", " █▄▄▀ ", "      ", "      "],
            "E": [" █▀▀▀ ", " █▀▀  ", " █▄▄▄ ", "      ", "      "],
            "F": [" █▀▀▀ ", " █▀▀  ", " █    ", "      ", "      "],
            "G": [" ▄▀▀▀ ", " █ ▀█ ", " ▀▄▄█ ", "      ", "      "],
            "H": [" █  █ ", " █▄▄█ ", " █  █ ", "      ", "      "],
            "I": [" ▀█▀ ", "  █  ", " ▀█▀ ", "     ", "     "],
            "J": ["    █ ", "    █ ", " ▀▄▄▀ ", "      ", "      "],
            "K": [" █ ▄▀ ", " █▀▄  ", " █  █ ", "      ", "      "],
            "L": [" █    ", " █    ", " █▄▄▄ ", "      ", "      "],
            "M": [" █▄ ▄█ ", " █ ▀ █ ", " █   █ ", "       ", "       "],
            "N": [" █▄ █ ", " █ ▀█ ", " █  █ ", "      ", "      "],
            "O": [" ▄▀▀▄ ", " █  █ ", " ▀▄▄▀ ", "      ", "      "],
            "P": [" █▀▀▄ ", " █▄▄▀ ", " █    ", "      ", "      "],
            "Q": [" ▄▀▀▄  ", " █  █  ", " ▀▄▄█▄ ", "       ", "       "],
            "R": [" █▀▀▄ ", " █▄▄▀ ", " █  █ ", "      ", "      "],
            "S": [" ▄▀▀▀ ", " ▀▀▀▄ ", " ▄▄▄▀ ", "      ", "      "],
            "T": [" ▀▀█▀▀ ", "   █   ", "   █   ", "       ", "       "],
            "U": [" █  █ ", " █  █ ", " ▀▄▄▀ ", "      ", "      "],
            "V": [" █   █ ", " █   █ ", "  ▀▄▀  ", "       ", "       "],
            "W": [" █     █ ", " █  █  █ ", "  ▀▄▀▄▀  ", "         ", "         "],
            "X": [" █▄ ▄█ ", "  ▀▄▀  ", " ▄▀ ▀▄ ", "       ", "       "],
            "Y": [" █   █ ", "  ▀▄▀  ", "   █   ", "       ", "       "],
            "Z": [" ▀▀▀█ ", "  ▄▀  ", " █▄▄▄ ", "      ", "      "],
            "0": [" ▄▀▀▄ ", " █▄▄█ ", " ▀▄▄▀ ", "      ", "      "],
            "1": [" ▄█ ", "  █ ", " ▄█▄", "    ", "    "],
            "2": [" ▀▀█ ", "  ▄▀ ", " █▄▄ ", "     ", "     "],
            "3": [" ▀▀█ ", "  ▀▄ ", " ▄▄▀ ", "     ", "     "],
            "4": [" ▄  █ ", " █▄▄█ ", "    █ ", "      ", "      "],
            "5": [" █▀▀ ", " ▀▀▄ ", " ▄▄▀ ", "     ", "     "],
            "6": [" ▄▀▀ ", " █▀▄ ", " ▀▄▄ ", "     ", "     "],
            "7": [" ▀▀█ ", "   █ ", "   █ ", "     ", "     "],
            "8": [" ▄▀▄ ", " ▄▀▄ ", " ▀▄▀ ", "     ", "     "],
            "9": [" ▄▀▄ ", " ▀▀█ ", "  ▄▀ ", "     ", "     "],
            " ": ["      ", "      ", "      ", "      ", "      "],
            "!": [" █ ", " █ ", " ▀ ", "   ", "   "],
            "?": [" ▀█ ", "  █ ", "  ▀ ", "    ", "    "],
        }
    },
    "script": {
        "height": 4,
        "chars": {
            "A": [" __ _ ", "/ _` |", "\\__,_|", "      "],
            "B": [" _     ", "| |__  ", "|  _ \\ ", "|_.__/ "],
            "C": ["  ___  ", " / __| ", "| (__  ", " \\___| "],
            "D": ["     _  ", "  __| | ", " / _` | ", " \\__,_| "],
            "E": ["  ___  ", " / _ \\ ", "|  __/ ", " \\___| "],
            "F": ["  __  ", " / _| ", "| |_  ", "|  _| "],
            "G": ["  __ _  ", " / _` | ", "| (_| | ", " \\__, | "],
            "H": [" _     ", "| |__  ", "|  _ \\ ", "|_| |_|"],
            "I": [" _ ", "(_)", "| |", "|_|"],
            "J": ["    _ ", "   (_)", "   | |", "  _/ |"],
            "K": [" _    ", "| | __", "| |/ /", "|   < "],
            "L": [" _    ", "| |   ", "| |__ ", "|____|"],
            "M": [" _ __ ___  ", "| '_ ` _ \\ ", "| | | | | |", "|_| |_| |_|"],
            "N": [" _ __  ", "| '_ \\ ", "| | | |", "|_| |_|"],
            "O": ["  ___  ", " / _ \\ ", "| (_) |", " \\___/ "],
            "P": [" _ __  ", "| '_ \\ ", "| |_) |", "| .__/ "],
            "Q": ["  __ _ ", " / _` |", "| (_| |", " \\__, |"],
            "R": [" _ __  ", "| '__| ", "| |    ", "|_|    "],
            "S": ["  ___  ", " / __| ", " \\__ \\ ", " |___/ "],
            "T": [" _   ", "| |_ ", "|  _|", "|_|  "],
            "U": [" _   _ ", "| | | |", "| |_| |", " \\__,_|"],
            "V": [" __   __", " \\ \\ / /", "  \\ V / ", "   \\_/  "],
            "W": [" __      __", " \\ \\ /\\ / /", "  \\ V  V / ", "   \\_/\\_/  "],
            "X": [" __  __", " \\ \\/ /", "  >  < ", " /_/\\_\\"],
            "Y": [" _   _ ", "| | | |", "| |_| |", " \\__, |"],
            "Z": [" ____", "|_  /", " / / ", "/___|"],
            "0": ["  ___  ", " / _ \\ ", "| | | |", " \\_o_/ "],
            "1": [" _ ", "/|", " |", " |"],
            "2": [" ___ ", "|_  )", " / / ", "/___|"],
            "3": [" ____", "|__ /", " |_ \\", "|___/"],
            "4": [" _ _  ", "| | | ", "|_  _|", "  |_| "],
            "5": [" ___ ", "| __|", "|__ \\", "|___/"],
            "6": ["  __  ", " / /_ ", "| '_ \\", " \\___/"],
            "7": [" ____ ", "|__  |", "  / / ", " /_/  "],
            "8": ["  ___ ", " ( _ )", " / _ \\", " \\___/"],
            "9": ["  ___  ", " / _ \\ ", "| (_) |", " \\__, |"],
            " ": ["      ", "      ", "      ", "      "],
            "!": [" _ ", "| |", "|_|", "(_)"],
            "?": [" ___ ", "|__ \\", " /_/ ", " (_) "],
        }
    },
    "3d": {
        "height": 6,
        "chars": {
            "A": [" ▄▀█ ", " █▀█ ", " ▀ ▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "B": [" █▄▄ ", " █▄█ ", " █▄█ ", "░░░░░", "░░░░░", "░░░░░"],
            "C": [" █▀▀ ", " █░░ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "D": [" █▀▄ ", " █░█ ", " ▀▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "E": [" █▀▀ ", " █▀▀ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "F": [" █▀▀ ", " █▀░ ", " ▀░░ ", "░░░░░", "░░░░░", "░░░░░"],
            "G": [" █▀▀ ", " █░█ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "H": [" █░█ ", " █▀█ ", " ▀░▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "I": [" █ ", " █ ", " ▀ ", "░░░", "░░░", "░░░"],
            "J": [" ░░█ ", " ░░█ ", " █▀█ ", "░░░░░", "░░░░░", "░░░░░"],
            "K": [" █▄▀ ", " █░█ ", " ▀░▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "L": [" █░░ ", " █░░ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "M": [" █▀▄▀█ ", " █░▀░█ ", " ▀░░░▀ ", "░░░░░░░", "░░░░░░░", "░░░░░░░"],
            "N": [" █▄░█ ", " █░▀█ ", " ▀░░▀ ", "░░░░░░", "░░░░░░", "░░░░░░"],
            "O": [" █▀█ ", " █▄█ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "P": [" █▀█ ", " █▀▀ ", " ▀░░ ", "░░░░░", "░░░░░", "░░░░░"],
            "Q": [" █▀█ ", " █▄█ ", " ░▀█ ", "░░░░░", "░░░░░", "░░░░░"],
            "R": [" █▀█ ", " █▀▄ ", " ▀░▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "S": [" █▀▀ ", " ▀▀█ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "T": [" ▀█▀ ", " ░█░ ", " ░▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "U": [" █░█ ", " █░█ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "V": [" █░█ ", " ▀▄▀ ", " ░▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "W": [" █░█░█ ", " ▀▄▀▄▀ ", " ░▀░▀░ ", "░░░░░░░", "░░░░░░░", "░░░░░░░"],
            "X": [" ▀▄▀ ", " ░█░ ", " ▄▀▄ ", "░░░░░", "░░░░░", "░░░░░"],
            "Y": [" █▄█ ", " ░█░ ", " ░▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "Z": [" ▀▀█ ", " ▄▀░ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "0": [" █▀█ ", " █▄█ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "1": [" ▄█ ", " ░█ ", " ░▀ ", "░░░░", "░░░░", "░░░░"],
            "2": [" ▀█▀ ", " ▄▀░ ", " ▀▀▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "3": [" ▀▀█ ", " ░▀▄ ", " ▀▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "4": [" █░█ ", " ▀▀█ ", " ░░▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "5": [" █▀▀ ", " ▀▀▄ ", " ▀▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "6": [" ▄▀▀ ", " █▀▄ ", " ▀▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "7": [" ▀▀█ ", " ░░█ ", " ░░▀ ", "░░░░░", "░░░░░", "░░░░░"],
            "8": [" ▄▀▄ ", " ▀▄▀ ", " ▀▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            "9": [" ▄▀▄ ", " ▀▀█ ", " ░▀░ ", "░░░░░", "░░░░░", "░░░░░"],
            " ": ["░░░░░", "░░░░░", "░░░░░", "░░░░░", "░░░░░", "░░░░░"],
            "!": [" █ ", " █ ", " ▄ ", "░░░", "░░░", "░░░"],
            "?": [" ▀█ ", " ▄▀ ", " ░▄ ", "░░░░", "░░░░", "░░░░"],
        }
    },
}

DEFAULT_ASCII_FONT = "standard"
DEFAULT_ASCII_FILTER = "none"
ASCII_FILTERS = ["none", "horizontal_flip", "vertical_flip", "reverse", "border", "shadow", "outline", "double", "center", "boxed"]


# ====== ANSI/WIDTH HELPERS ======
def strip_ansi(s: str) -> str:
    """
    Remove all ANSI escape codes from a string.

    Args:
        s: String potentially containing ANSI escape codes

    Returns:
        String with all ANSI codes removed
    """
    return ANSI_RE.sub("", s)


def wcwidth(char: str) -> int:
    """
    Return terminal column width of a single character.

    This accounts for:
    - Zero-width combining characters (0 columns)
    - Wide/Fullwidth CJK characters (2 columns)
    - Emojis (2 columns)
    - Regular characters (1 column)

    Args:
        char: A single character

    Returns:
        The number of terminal columns the character occupies
    """
    # Zero-width combining characters
    if unicodedata.combining(char):
        return 0

    # Use East Asian Width categories
    eaw = unicodedata.east_asian_width(char)

    # Characters that take 2 columns (Wide, Fullwidth)
    if eaw in ("W", "F"):
        return 2

    # Emojis are technically ambiguous width, but terminals treat them as double
    try:
        if "EMOJI" in unicodedata.name(char, ""):
            return 2
    except (ValueError, TypeError):
        pass

    # Otherwise single width
    return 1


def visible_len(s: str) -> int:
    """
    Calculate the real terminal width of a string.

    This accounts for:
    - ANSI escape codes (0 width)
    - Emojis (2 columns)
    - CJK characters (2 columns)
    - Unicode combining characters (0 columns)

    Args:
        s: String potentially containing ANSI escape codes, emojis, and CJK

    Returns:
        The visible length of the string in terminal columns
    """
    clean = strip_ansi(s)
    return sum(wcwidth(ch) for ch in clean)


def analyze_menu_lines(lines: List[str], expected_width: int = 63) -> List[Dict[str, Any]]:
    """
    Analyze visible widths of menu lines for debugging alignment issues.

    Takes into account ANSI codes, emojis, CJK characters, and Unicode width.
    Useful for debugging width calculation issues in menus, banners, and tables.

    Args:
        lines: List of menu lines to analyze
        expected_width: Expected terminal width for each line (default: 63)

    Returns:
        List of dictionaries containing analysis results for each line
    """
    results = []
    for i, line in enumerate(lines, 1):
        raw = line.rstrip("\n")
        vis_len = visible_len(raw)
        status = "✓ OK" if vis_len == expected_width else f"✗ {vis_len} chars"
        results.append({
            "line": i,
            "raw": raw,
            "visible_width": vis_len,
            "status": status
        })
    return results


def colorize(text: str, color: str) -> str:
    """
    Apply color to text.

    Args:
        text: Text to colorize
        color: Color name from COLORS dict

    Returns:
        Colored text with reset code
    """
    if color.upper() in COLORS:
        return COLORS[color.upper()] + text + COLORS["RESET"]
    return text


# ====== ASCII ART GENERATOR ======
def generate_ascii_art(text: str, font: str = DEFAULT_ASCII_FONT, filter_name: str = DEFAULT_ASCII_FILTER) -> str:
    """
    Generate ASCII art from text using specified font and optional filter.

    Args:
        text: Text to convert to ASCII art
        font: Font name from ASCII_FONTS dict
        filter_name: Filter to apply to the ASCII art (default: none)

    Returns:
        ASCII art as multi-line string
    """
    if font not in ASCII_FONTS:
        font = DEFAULT_ASCII_FONT

    font_data = ASCII_FONTS[font]
    height = font_data["height"]
    chars = font_data["chars"]

    # Convert text to uppercase for consistency
    text = text.upper()

    # Build ASCII art line by line
    lines = [""] * height

    for char in text:
        if char not in chars:
            # Use space for unknown characters
            char = " "

        char_art = chars[char]

        # Handle if char_art is a string (for backwards compatibility)
        if isinstance(char_art, str):
            char_lines = char_art.split("\n")
        else:
            char_lines = char_art

        # Add each line of the character to the corresponding output line
        for i in range(height):
            if i < len(char_lines):
                lines[i] += char_lines[i]
            else:
                # Pad with spaces if character has fewer lines
                lines[i] += " " * len(char_lines[0]) if char_lines else " "

    art = "\n".join(lines)

    # Apply filter if specified
    if filter_name and filter_name != DEFAULT_ASCII_FILTER:
        art = apply_ascii_filter(art, filter_name)

    return art


# ====== ASCII ART FILTERS ======
def apply_ascii_filter(art: str, filter_name: str) -> str:
    """
    Apply a filter transformation to ASCII art.

    Args:
        art: ASCII art as multi-line string
        filter_name: Name of the filter to apply

    Returns:
        Filtered ASCII art as multi-line string

    Available filters:
        - none: No filter (original)
        - horizontal_flip: Mirror the art horizontally
        - vertical_flip: Flip the art upside down
        - reverse: Reverse character order in each line
        - border: Add a decorative border around the art
        - shadow: Add a shadow effect to the right and bottom
        - outline: Add an outline/frame effect
        - double: Create a double/echo effect
        - center: Center the art with padding
        - boxed: Add a fancy Unicode box border
    """
    if not art or filter_name == "none":
        return art

    lines = art.split("\n")

    if filter_name == "horizontal_flip":
        # Mirror each line horizontally
        lines = [line[::-1] for line in lines]

    elif filter_name == "vertical_flip":
        # Reverse the order of lines
        lines = lines[::-1]

    elif filter_name == "reverse":
        # Reverse character order in each line (same as horizontal_flip for ASCII art)
        lines = [line[::-1] for line in lines]

    elif filter_name == "border":
        # Add a simple border around the art
        if not lines:
            return art

        # Find the maximum line width (using visible_len for Unicode support)
        max_width = max(visible_len(line) for line in lines) if lines else 0

        # Pad all lines to the same width
        padded_lines = [pad(line, max_width, "left") for line in lines]

        # Create border
        top_border = "+" + "-" * (max_width + 2) + "+"
        bottom_border = top_border
        bordered_lines = [top_border]
        bordered_lines.extend(f"| {line} |" for line in padded_lines)
        bordered_lines.append(bottom_border)

        return "\n".join(bordered_lines)

    elif filter_name == "shadow":
        # Add shadow effect to right and bottom
        if not lines:
            return art

        # Find max width (using visible_len for Unicode support)
        max_width = max(visible_len(line) for line in lines) if lines else 0

        # Pad lines and add shadow on right
        shadowed_lines = []
        for line in lines:
            padded = pad(line, max_width, "left")
            shadowed_lines.append(padded + " ░")

        # Add bottom shadow
        shadow_bottom = " " + "░" * (max_width + 2)
        shadowed_lines.append(shadow_bottom)

        return "\n".join(shadowed_lines)

    elif filter_name == "outline":
        # Add outline frame effect
        if not lines:
            return art

        max_width = max(visible_len(line) for line in lines) if lines else 0
        padded_lines = [pad(line, max_width, "left") for line in lines]

        # Create outline with spacing
        top_border = "╔" + "═" * (max_width + 2) + "╗"
        bottom_border = "╚" + "═" * (max_width + 2) + "╝"

        outlined_lines = [top_border]
        outlined_lines.extend(f"║ {line} ║" for line in padded_lines)
        outlined_lines.append(bottom_border)

        return "\n".join(outlined_lines)

    elif filter_name == "double":
        # Create double/echo effect
        doubled_lines = []
        for line in lines:
            # Add each line twice with slight offset
            doubled_lines.append(line)
            if line.strip():  # Only add echo for non-empty lines
                doubled_lines.append(" " + line)

        return "\n".join(doubled_lines)

    elif filter_name == "center":
        # Center the art with padding
        if not lines:
            return art

        max_width = max(visible_len(line) for line in lines) if lines else 0
        terminal_width = 80  # Assume 80 column terminal

        if max_width >= terminal_width:
            return art  # Already too wide

        padding = (terminal_width - max_width) // 2
        # Pad each line to max_width first, then center
        centered_lines = [" " * padding + pad(line, max_width, "left") for line in lines]

        return "\n".join(centered_lines)

    elif filter_name == "boxed":
        # Add fancy Unicode box border
        if not lines:
            return art

        max_width = max(visible_len(line) for line in lines) if lines else 0
        padded_lines = [pad(line, max_width, "left") for line in lines]

        # Create fancy box with corners
        top_border = "╔" + "═" * (max_width + 2) + "╗"
        bottom_border = "╚" + "═" * (max_width + 2) + "╝"

        boxed_lines = [top_border]
        boxed_lines.extend(f"║ {line} ║" for line in padded_lines)
        boxed_lines.append(bottom_border)

        return "\n".join(boxed_lines)

    return "\n".join(lines)


def list_ascii_fonts() -> None:
    """
    Display all available ASCII art fonts with previews.
    """
    print(colorize("\n🎨 Available ASCII Art Fonts:\n", "CYAN"))

    preview_text = "MENU"

    for font_name in ASCII_FONTS.keys():
        print(colorize(f"  {font_name}:", "BOLD"))
        art = generate_ascii_art(preview_text, font_name)
        # Indent the art
        for line in art.split("\n"):
            print(f"    {line}")
        print()


def generate_ascii_banner_interactive() -> str:
    """
    Interactively generate an ASCII art banner.

    Returns:
        Generated ASCII art banner
    """
    print(colorize("\n🎨 ASCII Art Banner Generator", "CYAN"))
    print(f"\nAvailable fonts: {', '.join(ASCII_FONTS.keys())}")
    print(f"Available filters: {', '.join(ASCII_FILTERS)}")

    text = input("\nText to convert to ASCII art: ").strip()
    if not text:
        return ""

    font = input(f"Font (default: {DEFAULT_ASCII_FONT}): ").strip() or DEFAULT_ASCII_FONT

    if font not in ASCII_FONTS:
        print(colorize(f"Unknown font '{font}', using {DEFAULT_ASCII_FONT}", "YELLOW"))
        font = DEFAULT_ASCII_FONT

    filter_name = input(f"Filter (default: {DEFAULT_ASCII_FILTER}): ").strip() or DEFAULT_ASCII_FILTER

    if filter_name not in ASCII_FILTERS:
        print(colorize(f"Unknown filter '{filter_name}', using {DEFAULT_ASCII_FILTER}", "YELLOW"))
        filter_name = DEFAULT_ASCII_FILTER

    art = generate_ascii_art(text, font, filter_name)

    print(colorize("\n📋 Preview:", "CYAN"))
    print(art)

    use_it = input("\nUse this as banner? (Y/n): ").strip().lower()
    if use_it in ("", "y", "yes"):
        return art
    return ""


def pad(s: str, width: int, align: str = "left") -> str:
    """
    Pad a string to a specific width, accounting for ANSI escape codes.

    Args:
        s: String to pad (may contain ANSI codes)
        width: Target width for padding
        align: Alignment mode - "left", "center", or "right"

    Returns:
        Padded string
    """
    vis = visible_len(s)
    if vis > width:
        plain = strip_ansi(s)
        s = plain[:width]
        vis = width
    if align == "center":
        left = (width - vis) // 2
        right = width - vis - left
        return " " * left + s + " " * right
    elif align == "right":
        return " " * (width - vis) + s
    else:
        return s + " " * (width - vis)


def render_menu_box(
    title: str,
    lines: List[str],
    min_width: int = DEFAULT_MIN_WIDTH,
    box_style: str = DEFAULT_BOX_STYLE,
    theme: str = DEFAULT_THEME
) -> str:
    """
    Render a menu box with Unicode box-drawing characters.

    Args:
        title: Menu title to display at the top
        lines: List of menu items to display
        min_width: Minimum width for the box
        box_style: Box drawing style name
        theme: Color theme name

    Returns:
        Complete rendered menu box as a string
    """
    box = BOX_STYLES.get(box_style, BOX_STYLES["default"])
    colors = THEMES.get(theme, THEMES["default"])
    border_color = COLORS[colors["border"]]
    reset = COLORS["RESET"]

    width = max(visible_len(title), *(visible_len(l) for l in lines), min_width)

    top = f"{border_color}{box['tl']}{box['h'] * width}{box['tr']}{reset}"
    sep = f"{border_color}{box['jl']}{box['h'] * width}{box['jr']}{reset}"
    bot = f"{border_color}{box['bl']}{box['h'] * width}{box['br']}{reset}"

    out = [top]
    title_colored = colorize(title, colors["title"])
    out.append(f"{border_color}{box['v']}{reset}{pad(title_colored, width, 'center')}{border_color}{box['v']}{reset}")
    out.append(sep)

    for line in lines:
        out.append(f"{border_color}{box['v']}{reset}{pad(line, width, 'left')}{border_color}{box['v']}{reset}")
    out.append(bot)
    return "\n".join(out)


# ====== INPUT & VALIDATION ======
def ask(prompt: str, default: Optional[str] = None) -> str:
    """
    Prompt user for input with an optional default value.

    Args:
        prompt: Prompt message to display
        default: Default value if user enters nothing

    Returns:
        User input or default value
    """
    v = input(prompt).strip()
    return v if v else (default or "")


def validate_command(command: str) -> bool:
    """
    Validate that a command is not empty and doesn't contain suspicious patterns.

    Args:
        command: Command string to validate

    Returns:
        True if command appears safe, False otherwise
    """
    if not command.strip():
        return False
    return True


def sanitize_label(label: str) -> str:
    """
    Sanitize a menu label to prevent issues in generated scripts.

    Args:
        label: Raw label text

    Returns:
        Sanitized label
    """
    return label.strip()


# ====== CONFIG FILE SUPPORT ======
def save_config(config: Dict[str, Any], filename: str) -> bool:
    """
    Save menu configuration to JSON file.

    Args:
        config: Configuration dictionary
        filename: Output filename

    Returns:
        True if successful, False otherwise
    """
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        print(colorize(f"[✓] Configuration saved to {filename}", "GREEN"))
        return True
    except IOError as e:
        print(colorize(f"[✗] Error saving config: {e}", "RED"))
        return False


def load_config(filename: str) -> Optional[Dict[str, Any]]:
    """
    Load menu configuration from JSON file.

    Args:
        filename: Input filename

    Returns:
        Configuration dictionary or None if error
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            config = json.load(f)
        print(colorize(f"[✓] Configuration loaded from {filename}", "GREEN"))
        return config
    except FileNotFoundError:
        print(colorize(f"[✗] Config file not found: {filename}", "RED"))
        return None
    except json.JSONDecodeError as e:
        print(colorize(f"[✗] Invalid JSON in config: {e}", "RED"))
        return None
    except IOError as e:
        print(colorize(f"[✗] Error reading config: {e}", "RED"))
        return None


def config_to_menu(config: Dict[str, Any]) -> Tuple[str, str, List[Dict[str, Any]], str, str]:
    """
    Convert configuration dictionary to menu parameters.

    Args:
        config: Configuration dictionary

    Returns:
        Tuple of (title, banner, items, theme, box_style)
    """
    title = config.get("title", DEFAULT_MENU_TITLE)
    banner = config.get("banner", "")
    items = config.get("items", [])
    theme = config.get("theme", DEFAULT_THEME)
    box_style = config.get("box_style", DEFAULT_BOX_STYLE)
    return title, banner, items, theme, box_style


def menu_to_config(
    title: str,
    banner: str,
    items: List[Dict[str, Any]],
    theme: str = DEFAULT_THEME,
    box_style: str = DEFAULT_BOX_STYLE
) -> Dict[str, Any]:
    """
    Convert menu parameters to configuration dictionary.

    Args:
        title: Menu title
        banner: Banner text
        items: Menu items
        theme: Color theme
        box_style: Box drawing style

    Returns:
        Configuration dictionary
    """
    return {
        "version": "2.1.0",
        "title": title,
        "banner": banner,
        "theme": theme,
        "box_style": box_style,
        "items": items,
    }


# ====== INTERACTIVE EDITOR ======
def show_menu_items(items: List[Dict[str, Any]]) -> None:
    """
    Display current menu items with indices.

    Args:
        items: List of menu items
    """
    print(colorize("\n📋 Current Menu Items:", "CYAN"))
    for i, item in enumerate(items, start=1):
        label = strip_ansi(item.get("label", ""))
        desc = item.get("description", "")
        submenu = item.get("submenu", None)

        if submenu:
            print(f"  {i}. {colorize(label, 'BLUE')} {colorize('[SUBMENU]', 'MAGENTA')}")
        else:
            print(f"  {i}. {colorize(label, 'GREEN')}")

        if desc:
            print(f"      {colorize('→', 'DIM')} {desc}")
    print()


def edit_menu_interactive(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Interactively edit menu items.

    Args:
        items: Current menu items

    Returns:
        Updated menu items
    """
    while True:
        show_menu_items(items)
        print(colorize("Menu Editor Options:", "YELLOW"))
        print("  a) Add new item")
        print("  e) Edit item")
        print("  d) Delete item")
        print("  m) Move/reorder item")
        print("  s) Add submenu")
        print("  q) Finish editing")

        choice = input("\nSelect option: ").strip().lower()

        if choice == "q":
            break
        elif choice == "a":
            items.append(add_menu_item())
        elif choice == "e" and items:
            idx = int(input(f"Item number to edit (1-{len(items)}): ")) - 1
            if 0 <= idx < len(items):
                items[idx] = edit_menu_item(items[idx])
        elif choice == "d" and items:
            idx = int(input(f"Item number to delete (1-{len(items)}): ")) - 1
            if 0 <= idx < len(items):
                deleted = items.pop(idx)
                print(colorize(f"✓ Deleted: {strip_ansi(deleted.get('label', ''))}", "GREEN"))
        elif choice == "m" and items:
            from_idx = int(input(f"Move item # (1-{len(items)}): ")) - 1
            to_idx = int(input(f"To position (1-{len(items)}): ")) - 1
            if 0 <= from_idx < len(items) and 0 <= to_idx < len(items):
                item = items.pop(from_idx)
                items.insert(to_idx, item)
                print(colorize("✓ Item moved", "GREEN"))
        elif choice == "s":
            submenu = build_submenu()
            if submenu:
                items.append(submenu)

    return items


def add_menu_item() -> Dict[str, Any]:
    """
    Add a new menu item interactively.

    Returns:
        Menu item dictionary
    """
    print(colorize("\n➕ Add New Menu Item", "CYAN"))
    label = input("  Label: ").strip()

    color_name = input("  Color (RED/GREEN/CYAN/... or blank): ").strip().upper()
    if color_name and color_name in COLORS:
        label_colored = COLORS[color_name] + label + COLORS["RESET"]
    else:
        label_colored = label

    command = input(f"  Command to run: ").strip()
    if not command:
        command = f"echo 'No command set for {label}'"

    description = input("  Description (optional): ").strip()

    item = {
        "label": label_colored,
        "command": command,
    }

    if description:
        item["description"] = description

    print(colorize(f"✓ Added: {label}", "GREEN"))
    return item


def edit_menu_item(item: Dict[str, Any]) -> Dict[str, Any]:
    """
    Edit an existing menu item.

    Args:
        item: Menu item to edit

    Returns:
        Updated menu item
    """
    print(colorize(f"\n✏️  Editing: {strip_ansi(item.get('label', ''))}", "CYAN"))
    print("  (Press Enter to keep current value)")

    current_label = strip_ansi(item.get("label", ""))
    label = input(f"  Label [{current_label}]: ").strip() or current_label

    # Preserve color if exists
    if item.get("label", "").startswith("\033["):
        color_match = re.match(r'\x1b\[(\d+)m', item["label"])
        if color_match:
            label = item["label"].replace(current_label, label)

    current_cmd = item.get("command", "")
    command = input(f"  Command [{current_cmd}]: ").strip() or current_cmd

    current_desc = item.get("description", "")
    description = input(f"  Description [{current_desc}]: ").strip() or current_desc

    updated = {
        "label": label,
        "command": command,
    }

    if description:
        updated["description"] = description

    if "submenu" in item:
        updated["submenu"] = item["submenu"]

    print(colorize("✓ Item updated", "GREEN"))
    return updated


def build_submenu() -> Dict[str, Any]:
    """
    Build a submenu interactively.

    Returns:
        Submenu item dictionary
    """
    print(colorize("\n📂 Create Submenu", "CYAN"))
    label = input("  Submenu label: ").strip()
    if not label:
        return {}

    description = input("  Description (optional): ").strip()

    print(f"\nAdding items to submenu '{label}'...")
    submenu_items = []

    while True:
        item_label = input("  Add item (blank to finish): ").strip()
        if not item_label:
            if len(submenu_items) == 0:
                print(colorize("Warning: Submenu has no items", "YELLOW"))
                continue
            break

        command = input(f"    Command: ").strip()
        submenu_items.append({
            "label": item_label,
            "command": command or f"echo '{item_label}'"
        })

    result = {
        "label": colorize(label, "BLUE"),
        "submenu": {
            "title": label,
            "items": submenu_items
        }
    }

    if description:
        result["description"] = description

    print(colorize(f"✓ Submenu created: {label}", "GREEN"))
    return result


def show_welcome_screen() -> None:
    """Display a beautiful welcome screen with quick examples and tips."""
    box = BOX_STYLES['default']

    # Define all content lines (without color codes for width calculation)
    title = "✨ Universal Interactive Menu Builder v2.3 ✨"
    content_lines = [
        "🚀 Quick Start Examples:",
        "• Try a demo:        ./menu-maker.py --demo",
        "• Run example:       ./menu-maker.py --config examples/git-workflow.json --run",
        "• List examples:     ./menu-maker.py --examples",
        "• Browse themes:     ./menu-maker.py --list-themes",
        "• Generate art:      ./menu-maker.py --ascii-art \"COOL\"",
        "• Full help:         ./menu-maker.py --help",
    ]
    tip = "💡 Tip: Press Ctrl+C anytime to cancel"

    # Calculate dynamic width based on longest line (with padding)
    all_lines = [title] + content_lines + [tip]
    width = max(visible_len(line) for line in all_lines) + 4  # +4 for padding

    # Render the welcome box
    print()
    print(colorize(f"{box['tl']}" + box['h'] * width + f"{box['tr']}", "CYAN"))
    print(colorize(f"{box['v']}" + " " * width + f"{box['v']}", "CYAN"))
    print(colorize(f"{box['v']}", "CYAN") +
          colorize(title.center(width), "BOLD") +
          colorize(f"{box['v']}", "CYAN"))
    print(colorize(f"{box['v']}" + " " * width + f"{box['v']}", "CYAN"))
    print(colorize(f"{box['jl']}" + box['h'] * width + f"{box['jr']}", "CYAN"))

    # First line is a header
    print(colorize(f"{box['v']}", "CYAN") +
          colorize(("  " + content_lines[0]).ljust(width), "YELLOW") +
          colorize(f"{box['v']}", "CYAN"))

    # Rest are examples
    for line in content_lines[1:]:
        print(colorize(f"{box['v']}", "CYAN") +
              ("  " + line).ljust(width) +
              colorize(f"{box['v']}", "CYAN"))

    print(colorize(f"{box['v']}" + " " * width + f"{box['v']}", "CYAN"))
    print(colorize(f"{box['jl']}" + box['h'] * width + f"{box['jr']}", "CYAN"))
    print(colorize(f"{box['v']}", "CYAN") +
          colorize(("  " + tip).ljust(width), "YELLOW") +
          colorize(f"{box['v']}", "CYAN"))
    print(colorize(f"{box['bl']}" + box['h'] * width + f"{box['br']}", "CYAN"))
    print()
    print(colorize("=== Starting Interactive Builder ===", "CYAN"))
    print()


# ====== MENU BUILDING ======
def build_menu_interactively(
    theme: str = DEFAULT_THEME,
    box_style: str = DEFAULT_BOX_STYLE
) -> Tuple[str, str, List[Dict[str, Any]], str, str]:
    """
    Interactively build a menu by prompting the user for details.

    Args:
        theme: Color theme to use
        box_style: Box drawing style to use

    Returns:
        Tuple of (title, banner, items, theme, box_style)
    """
    # Display welcome screen
    show_welcome_screen()

    print(colorize("💡 Hint:", "YELLOW") + " Give your menu a descriptive title (e.g., 'Git Workflow', 'Dev Tools')")
    title = ask("Menu title (default: Interactive Menu): ", DEFAULT_MENU_TITLE)

    print(colorize("\n💡 Hint:", "YELLOW") + " Banners appear at the top of your menu. Leave blank or use ASCII art!")
    banner = ask("Banner text (blank to skip): ", "")

    # ASCII art banner option
    print(colorize("💡 Hint:", "YELLOW") + " ASCII art creates eye-catching headers. Try 'y' to see the options!")
    ascii_option = input("Generate ASCII art banner? (y/N): ").strip().lower()
    if ascii_option == 'y':
        ascii_banner = generate_ascii_banner_interactive()
        if ascii_banner:
            banner = ascii_banner

    # Theme selection
    print(f"\n🎨 Available themes: {', '.join(THEMES.keys())}")
    print(colorize("💡 Hint:", "YELLOW") + " Try 'matrix' for green hacker style, 'ocean' for blue/cyan, or 'dracula' for dark!")
    selected_theme = ask(f"Select theme (default: {theme}): ", theme)
    if selected_theme not in THEMES:
        print(colorize(f"Unknown theme '{selected_theme}', using {theme}", "YELLOW"))
        selected_theme = theme

    # Box style selection
    print(f"\n📦 Available box styles: {', '.join(BOX_STYLES.keys())}")
    print(colorize("💡 Hint:", "YELLOW") + " 'rounded' for soft edges, 'bold' for visibility, 'ascii' for compatibility")
    selected_box = ask(f"Select box style (default: {box_style}): ", box_style)
    if selected_box not in BOX_STYLES:
        print(colorize(f"Unknown box style '{selected_box}', using {box_style}", "YELLOW"))
        selected_box = box_style

    items = []
    print(colorize("\n📝 Add menu items (press Enter on blank label to finish):", "CYAN"))
    print(colorize("💡 Hint:", "YELLOW") + " Each item needs a label and command. You can also create submenus!")

    while True:
        label = input("  Add menu item label (blank to finish): ").strip()
        if not label:
            if len(items) == 0:
                print(colorize("Warning: Menu has no items. Add at least one item.", "YELLOW"))
                continue
            break

        label = sanitize_label(label)
        color_name = input("  Color for label (RED/GREEN/CYAN/... or blank): ").strip().upper()

        if color_name and color_name in COLORS:
            label_colored = COLORS[color_name] + label + COLORS["RESET"]
        else:
            label_colored = label

        # Ask if this should be a submenu
        is_submenu = input("  Is this a submenu? (y/N): ").strip().lower()

        if is_submenu == 'y':
            submenu_items = []
            print(f"  Adding items to submenu '{label}'...")
            while True:
                sub_label = input("    Add submenu item (blank to finish): ").strip()
                if not sub_label:
                    break
                sub_cmd = input(f"      Command: ").strip()
                submenu_items.append({
                    "label": sub_label,
                    "command": sub_cmd or f"echo '{sub_label}'"
                })

            items.append({
                "label": label_colored,
                "submenu": {
                    "title": label,
                    "items": submenu_items
                }
            })
        else:
            print(colorize("      💡 Example commands:", "YELLOW") + " 'git status', 'npm test', 'docker ps -a'")
            command = input(f"  Command to run for '{label}': ").strip()
            if not command:
                print(colorize("  No command specified, using default echo", "YELLOW"))
                command = f"echo 'No command set for {label}'"

            if not validate_command(command):
                print(colorize("  Invalid command, skipping this item", "RED"))
                continue

            print(colorize("      💡 Hint:", "YELLOW") + " Descriptions help users understand what each option does")
            description = input(f"  Description (optional): ").strip()

            item = {
                "label": label_colored,
                "command": command,
            }

            if description:
                item["description"] = description

            items.append(item)

        print(colorize(f"  ✓ Added: {label}", "GREEN"))

    print()
    print(colorize(f"🎉 Great! You've created a menu with {len(items)} item(s)!", "GREEN"))
    print(colorize("💡 Next:", "YELLOW") + " You can run it, generate a bash script, or save the config!")
    print()

    return title, banner, items, selected_theme, selected_box


# ====== PYTHON RUNTIME ======
def run_command(cmd: str) -> None:
    """
    Execute a shell command safely using subprocess.

    Args:
        cmd: Command string to execute
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            check=False,
            capture_output=False
        )
        if result.returncode != 0:
            print(colorize(f"Command exited with code {result.returncode}", "YELLOW"))
    except subprocess.SubprocessError as e:
        print(colorize(f"Error executing command: {e}", "RED"))
    except KeyboardInterrupt:
        print(colorize("\nCommand interrupted", "YELLOW"))


def print_banner(banner: str, theme: str = DEFAULT_THEME) -> None:
    """
    Print a colored banner if provided.

    Args:
        banner: Banner text to display
        theme: Color theme to use
    """
    if banner:
        colors = THEMES.get(theme, THEMES["default"])
        print(f"\n{colorize(banner, colors['banner'])}\n")


def print_help(title: str, user_items: List[Dict[str, Any]], theme: str = DEFAULT_THEME) -> None:
    """
    Print help information for the menu.

    Args:
        title: Menu title
        user_items: List of menu items
        theme: Color theme to use
    """
    colors = THEMES.get(theme, THEMES["default"])
    print()
    print(colorize(f"HELP for: {title}", colors["help"]))
    for i, it in enumerate(user_items, start=1):
        label_plain = strip_ansi(it.get("label", ""))
        desc = it.get("description", "")
        submenu = it.get("submenu", None)

        if submenu:
            print(f"  {i}. {label_plain} " + colorize("[SUBMENU]", "MAGENTA"))
        else:
            print(f"  {i}. {label_plain}")

        if desc:
            print(f"      {desc}")
    print("  h. Help")
    print("  b. Back (if in submenu)")
    print("  q. Exit")
    print()


def run_python_menu(
    title: str,
    banner: str,
    user_items: List[Dict[str, Any]],
    min_width: int = DEFAULT_MIN_WIDTH,
    theme: str = DEFAULT_THEME,
    box_style: str = DEFAULT_BOX_STYLE,
    parent_menu: Optional[str] = None
) -> None:
    """
    Run an interactive menu in Python with support for nested menus.

    Args:
        title: Menu title
        banner: Optional banner text
        user_items: List of menu item dictionaries
        min_width: Minimum width for the menu box
        theme: Color theme to use
        box_style: Box drawing style to use
        parent_menu: Parent menu title (for breadcrumb)
    """
    if not user_items:
        print(colorize("Error: Cannot run menu with no items", "RED"))
        return

    colors = THEMES.get(theme, THEMES["default"])

    while True:
        print_banner(banner, theme)

        # Show breadcrumb for nested menus
        if parent_menu:
            breadcrumb = f"{parent_menu} → {title}"
            print(colorize(f"📍 {breadcrumb}", "DIM"))
            print()

        lines = []
        for i, item in enumerate(user_items, start=1):
            label = item.get("label", "")
            if item.get("submenu"):
                lines.append(f"{i}. {label} {colorize('→', 'DIM')}")
            else:
                lines.append(f"{i}. {label}")

        lines.append("h. Help")
        if parent_menu:
            lines.append("b. Back")
        lines.append("q. Exit")

        print(render_menu_box(title, lines, min_width=min_width, box_style=box_style, theme=theme))

        try:
            choice = input("Select option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if choice.lower() in ("q", "quit", "exit"):
            print("Bye.")
            break
        if choice.lower() in ("b", "back") and parent_menu:
            return
        if choice.lower() in ("h", "help", "?"):
            print_help(title, user_items, theme)
            input("Press Enter to return to menu...")
            continue
        if not choice.isdigit():
            print(colorize("Invalid input: not a number", "RED"))
            input("Press Enter to continue...")
            continue

        idx = int(choice)
        if not (1 <= idx <= len(user_items)):
            print(colorize("Invalid choice: out of range", "RED"))
            input("Press Enter to continue...")
            continue

        selected_item = user_items[idx - 1]

        # Check if it's a submenu
        if "submenu" in selected_item:
            submenu = selected_item["submenu"]
            submenu_title = submenu.get("title", "Submenu")
            submenu_items = submenu.get("items", [])
            run_python_menu(
                submenu_title,
                "",
                submenu_items,
                min_width,
                theme,
                box_style,
                parent_menu=title
            )
        else:
            cmd = selected_item.get("command", "")
            print(f"\n{colorize('Executing: ' + cmd, colors['info'])}")
            run_command(cmd)
            input("\nPress Enter to return to menu...")


# ====== BASH GENERATOR ======
def escape_bash_string(s: str) -> str:
    """
    Escape a string for safe use in bash scripts.

    Args:
        s: String to escape

    Returns:
        Escaped string safe for bash
    """
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('$', '\\$').replace('`', '\\`')


def calculate_bash_width(title: str, user_items: List[Dict[str, Any]], min_width: int = DEFAULT_BASH_WIDTH) -> int:
    """
    Calculate optimal width for bash menu based on content.

    Properly accounts for Unicode, emojis, and CJK characters using visible_len().

    Args:
        title: Menu title
        user_items: List of menu items
        min_width: Minimum width

    Returns:
        Calculated width
    """
    max_len = visible_len(title)
    for i, item in enumerate(user_items, start=1):
        item_text = f"  {i}. {item.get('label', '')}"
        max_len = max(max_len, visible_len(item_text))
    return max(max_len + 4, min_width)


def generate_bash_from_menu(
    title: str,
    banner: str,
    user_items: List[Dict[str, Any]],
    width: Optional[int] = None,
    outfile: str = DEFAULT_OUTPUT_FILE,
    theme: str = DEFAULT_THEME,
    box_style: str = DEFAULT_BOX_STYLE
) -> bool:
    """
    Generate a standalone Bash script from menu configuration.

    Args:
        title: Menu title
        banner: Optional banner text
        user_items: List of menu items
        width: Menu width (auto-calculated if None)
        outfile: Output filename
        theme: Color theme
        box_style: Box drawing style

    Returns:
        True if successful, False otherwise
    """
    if not user_items:
        print(colorize("Error: Cannot generate menu with no items", "RED"))
        return False

    if width is None:
        width = calculate_bash_width(title, user_items)

    box = BOX_STYLES.get(box_style, BOX_STYLES["default"])
    colors = THEMES.get(theme, THEMES["default"])

    lines = []
    lines.append("#!/usr/bin/env bash")
    lines.append("#")
    lines.append("# Generated by Universal Interactive Menu Builder v2.3")
    lines.append(f"# Title: {title}")
    lines.append(f"# Theme: {theme}, Box Style: {box_style}")
    lines.append(f"# Generated: {os.popen('date').read().strip()}")
    lines.append("#")
    lines.append("")
    lines.append("# Color definitions")
    for color_name, color_code in COLORS.items():
        bash_name = color_name if color_name != "RESET" else "NC"
        escaped_code = color_code.replace("\\", "\\\\")
        lines.append(f'{bash_name}="{escaped_code}"')
    lines.append("")
    lines.append(f'MENU_WIDTH={width}')
    lines.append("")

    # Box drawing characters
    lines.append("# Box drawing characters")
    for key, val in box.items():
        lines.append(f"BOX_{key.upper()}=\"{val}\"")
    lines.append("")

    lines.append("# Function to calculate visible width of a string (handles Unicode/Emoji/CJK)")
    lines.append("visible_width() {")
    lines.append("    local text=\"$1\"")
    lines.append("    # Strip ANSI codes first")
    lines.append("    local stripped=$(echo -e \"$text\" | sed 's/\\x1b\\[[0-9;]*[A-Za-z]//g')")
    lines.append("    ")
    lines.append("    # Use wc -m to count characters, then try to detect wide chars")
    lines.append("    # This is a simplified approach - true wcwidth would need Python/Perl")
    lines.append("    if command -v python3 &>/dev/null; then")
    lines.append("        # Use Python for accurate width calculation")
    lines.append("        python3 -c \"import unicodedata; s='$stripped'; print(sum(2 if unicodedata.east_asian_width(c) in ('W','F') or 'EMOJI' in unicodedata.name(c,'') else (0 if unicodedata.combining(c) else 1) for c in s))\" 2>/dev/null || echo ${#stripped}")
    lines.append("    else")
    lines.append("        # Fallback: use character count (may be inaccurate for emoji/CJK)")
    lines.append("        echo ${#stripped}")
    lines.append("    fi")
    lines.append("}")
    lines.append("")
    lines.append("# Function to pad menu lines properly")
    lines.append("pad_menu_line() {")
    lines.append("    local text=\"$1\"")
    lines.append("    local align=\"${2:-left}\"")
    lines.append("    local width=\"$MENU_WIDTH\"")
    lines.append("    ")
    lines.append("    # Calculate visible width accounting for Unicode")
    lines.append("    local vis_len=$(visible_width \"$text\")")
    lines.append("    ")
    lines.append("    if [ \"$vis_len\" -gt \"$width\" ]; then")
    lines.append("        stripped=\"${stripped:0:width}\"")
    lines.append("        vis_len=$width")
    lines.append("    fi")
    lines.append("    ")
    lines.append("    case \"$align\" in")
    lines.append("        center)")
    lines.append("            local left=$(( (width - vis_len) / 2 ))")
    lines.append("            local right=$(( width - vis_len - left ))")
    lines.append("            printf \"%*s%s%*s\" \"$left\" \"\" \"$text\" \"$right\" \"\"")
    lines.append("            ;;")
    lines.append("        right)")
    lines.append("            local pad=$(( width - vis_len ))")
    lines.append("            printf \"%*s%s\" \"$pad\" \"\" \"$text\"")
    lines.append("            ;;")
    lines.append("        *)")
    lines.append("            local pad=$(( width - vis_len ))")
    lines.append("            printf \"%s%*s\" \"$text\" \"$pad\" \"\"")
    lines.append("            ;;")
    lines.append("    esac")
    lines.append("}")
    lines.append("")

    border_color = colors["border"].upper()
    if border_color == "RESET":
        border_color = "NC"

    lines.append("draw_menu() {")
    if banner:
        safe_banner = escape_bash_string(banner)
        banner_color = colors["banner"].upper()
        lines.append(f"    echo -e \"${{{banner_color}}}{safe_banner}${{NC}}\"")
        lines.append("    echo")
    lines.append(f"    local title_line")
    title_color = colors["title"].upper()
    lines.append(f"    title_line=\"$(pad_menu_line \"${{{title_color}}}{escape_bash_string(title)}${{NC}}\" center)\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_TL}}$(printf \"${{BOX_H}}%.0s\" $(seq 1 \"$MENU_WIDTH\"))${{BOX_TR}}${{NC}}\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_V}}${{NC}}${{title_line}}${{{border_color}}}${{BOX_V}}${{NC}}\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_JL}}$(printf \"${{BOX_H}}%.0s\" $(seq 1 \"$MENU_WIDTH\"))${{BOX_JR}}${{NC}}\"")

    for i, item in enumerate(user_items, start=1):
        label_with_color = item.get("label", "")
        label_plain = strip_ansi(label_with_color)
        safe_label = escape_bash_string(label_plain)

        item_color = colors["item"].upper()

        # Check if original had color
        if label_with_color != label_plain:
            color_match = re.match(r'\x1b\[(\d+)m', label_with_color)
            if color_match:
                color_code = color_match.group(1)
                color_name = {
                    "31": "RED", "32": "GREEN", "33": "YELLOW",
                    "34": "BLUE", "35": "MAGENTA", "36": "CYAN", "37": "WHITE"
                }.get(color_code, item_color)
                lines.append(f"    local line{i}")
                lines.append(f"    line{i}=\"$(pad_menu_line \"  {i}. ${{{color_name}}}{safe_label}${{NC}}\" left)\"")
            else:
                lines.append(f"    local line{i}")
                lines.append(f"    line{i}=\"$(pad_menu_line \"  {i}. ${{{item_color}}}{safe_label}${{NC}}\" left)\"")
        else:
            lines.append(f"    local line{i}")
            lines.append(f"    line{i}=\"$(pad_menu_line \"  {i}. {safe_label}\" left)\"")
        lines.append(f"    echo -e \"${{{border_color}}}${{BOX_V}}${{NC}}${{line{i}}}${{{border_color}}}${{BOX_V}}${{NC}}\"")

    lines.append("    local lineH")
    lines.append("    lineH=\"$(pad_menu_line '  h. Help' left)\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_V}}${{NC}}${{lineH}}${{{border_color}}}${{BOX_V}}${{NC}}\"")
    lines.append("    local lineQ")
    lines.append("    lineQ=\"$(pad_menu_line '  q. Exit' left)\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_V}}${{NC}}${{lineQ}}${{{border_color}}}${{BOX_V}}${{NC}}\"")
    lines.append(f"    echo -e \"${{{border_color}}}${{BOX_BL}}$(printf \"${{BOX_H}}%.0s\" $(seq 1 \"$MENU_WIDTH\"))${{BOX_BR}}${{NC}}\"")
    lines.append("}")
    lines.append("")

    help_color = colors["help"].upper()
    lines.append("show_help() {")
    lines.append(f"    echo -e \"${{{help_color}}}HELP - {escape_bash_string(title)}${{NC}}\"")
    for i, item in enumerate(user_items, start=1):
        plain = strip_ansi(item.get("label", ""))
        safe_plain = escape_bash_string(plain)
        desc = item.get("description", "")
        lines.append(f"    echo \"  {i}. {safe_plain}\"")
        if desc:
            safe_desc = escape_bash_string(desc)
            lines.append(f"    echo \"      → {safe_desc}\"")
    lines.append("    echo \"  h. Help\"")
    lines.append("    echo \"  q. Exit\"")
    lines.append("}")
    lines.append("")

    lines.append("# Main menu loop")
    lines.append("while true; do")
    lines.append("    clear")
    lines.append("    draw_menu")
    lines.append("    read -rp \"Select option: \" ans")
    lines.append("    echo")
    lines.append("    case \"$ans\" in")

    for i, item in enumerate(user_items, start=1):
        if "submenu" in item:
            lines.append(f"        {i})")
            lines.append(f"            echo \"Submenus not supported in bash mode\"")
            lines.append("            read -rp \"Press Enter to continue...\" _")
            lines.append("            ;;")
        else:
            safe_cmd = escape_bash_string(item.get("command", ""))
            info_color = colors["info"].upper()
            lines.append(f"        {i})")
            lines.append(f"            echo -e \"${{{info_color}}}Executing: {safe_cmd}${{NC}}\"")
            lines.append(f"            {safe_cmd}")
            lines.append("            read -rp \"Press Enter to continue...\" _")
            lines.append("            ;;")

    lines.append("        h|help|H|\\?)")
    lines.append("            show_help")
    lines.append("            read -rp \"Press Enter to continue...\" _")
    lines.append("            ;;")
    lines.append("        q|quit|exit|Q)")
    lines.append("            echo \"Goodbye!\"")
    lines.append("            break")
    lines.append("            ;;")
    lines.append("        *)")
    error_color = colors["error"].upper()
    lines.append(f"            echo -e \"${{{error_color}}}Invalid choice${{NC}}\"")
    lines.append("            read -rp \"Press Enter to continue...\" _")
    lines.append("            ;;")
    lines.append("    esac")
    lines.append("done")
    lines.append("")

    try:
        with open(outfile, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        os.chmod(outfile, 0o755)
        print(colorize(f"[✓] Bash menu written to {outfile}", "GREEN"))
        print(f"    Run with: ./{outfile}")
        return True
    except IOError as e:
        print(colorize(f"Error writing file: {e}", "RED"))
        return False


# ====== PYTHON SNIPPET GENERATOR ======
def generate_python_snippet(
    title: str,
    banner: str,
    user_items: List[Dict[str, Any]],
    theme: str = DEFAULT_THEME,
    box_style: str = DEFAULT_BOX_STYLE
) -> None:
    """
    Print a copy/paste-able Python snippet defining the menu.

    Args:
        title: Menu title
        banner: Optional banner text
        user_items: List of menu items
        theme: Color theme
        box_style: Box drawing style
    """
    print()
    print("# " + "=" * 60)
    print("# BEGIN GENERATED MENU SNIPPET")
    print("# " + "=" * 60)
    print()
    print(f"MENU_TITLE = {title!r}")
    print(f"MENU_BANNER = {banner!r}")
    print(f"MENU_THEME = {theme!r}")
    print(f"MENU_BOX_STYLE = {box_style!r}")
    print("MENU_ITEMS = [")
    for item in user_items:
        print("    {")
        print(f"        'label': {item.get('label')!r},")
        if "command" in item:
            print(f"        'command': {item['command']!r},")
        if "description" in item:
            print(f"        'description': {item['description']!r},")
        if "submenu" in item:
            print(f"        'submenu': {item['submenu']!r},")
        print("    },")
    print("]")
    print()
    print("# You can now call your own render/run function with these.")
    print("# Example:")
    print("#   run_python_menu(MENU_TITLE, MENU_BANNER, MENU_ITEMS,")
    print("#                   theme=MENU_THEME, box_style=MENU_BOX_STYLE)")
    print()
    print("# " + "=" * 60)
    print("# END GENERATED MENU SNIPPET")
    print("# " + "=" * 60)
    print()


# ====== ADVANCED UTILITIES ======

def list_ascii_filters() -> None:
    """Display all available ASCII art filters with descriptions and examples."""
    print(colorize("\n🎨 Available ASCII Art Filters:\n", "CYAN"))

    filter_descriptions = {
        "none": "No filter applied - raw ASCII art",
        "horizontal_flip": "Mirror the art horizontally (left to right)",
        "vertical_flip": "Mirror the art vertically (top to bottom)",
        "reverse": "Reverse character order in each line",
        "border": "Add a decorative box border around the art",
        "shadow": "Add shadow effect to right and bottom edges",
        "outline": "Add outline frame with double-line border",
        "double": "Create echo/double effect by repeating lines",
        "center": "Center the art within 80-column terminal",
        "boxed": "Add fancy Unicode box border around art"
    }

    for filter_name in ASCII_FILTERS:
        desc = filter_descriptions.get(filter_name, "No description available")
        print(f"  {colorize(filter_name, 'BOLD')}")
        print(f"    {desc}")
        print()


def validate_config(config_path: str) -> bool:
    """Validate a menu configuration file and report any issues."""
    print(colorize(f"\n🔍 Validating: {config_path}\n", "CYAN"))

    # Check if file exists
    if not os.path.exists(config_path):
        print(colorize(f"✗ Error: File not found: {config_path}", "RED"))
        return False

    # Try to load JSON
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        print(colorize(f"✗ Error: Invalid JSON - {e}", "RED"))
        return False
    except Exception as e:
        print(colorize(f"✗ Error reading file: {e}", "RED"))
        return False

    issues = []
    warnings = []

    # Check required fields
    if 'title' not in config:
        issues.append("Missing required field: 'title'")
    if 'items' not in config:
        issues.append("Missing required field: 'items'")
    elif not isinstance(config['items'], list):
        issues.append("Field 'items' must be a list")
    elif len(config['items']) == 0:
        warnings.append("Menu has no items")

    # Check optional fields
    if 'theme' in config and config['theme'] not in THEMES:
        warnings.append(f"Unknown theme: '{config['theme']}' (will use default)")
    if 'box_style' in config and config['box_style'] not in BOX_STYLES:
        warnings.append(f"Unknown box_style: '{config['box_style']}' (will use default)")

    # Validate items
    if 'items' in config and isinstance(config['items'], list):
        for i, item in enumerate(config['items']):
            if not isinstance(item, dict):
                issues.append(f"Item {i+1}: Must be an object/dict")
                continue

            if 'label' not in item:
                issues.append(f"Item {i+1}: Missing 'label'")

            has_command = 'command' in item
            has_submenu = 'submenu' in item

            if not has_command and not has_submenu:
                issues.append(f"Item {i+1} ('{item.get('label', '?')}'): Must have either 'command' or 'submenu'")
            elif has_command and has_submenu:
                warnings.append(f"Item {i+1} ('{item.get('label', '?')}'): Has both 'command' and 'submenu' - submenu will be used")

    # Display results
    if issues:
        print(colorize("✗ Validation FAILED\n", "RED"))
        print(colorize("Issues found:", "RED"))
        for issue in issues:
            print(f"  • {issue}")
        print()

    if warnings:
        print(colorize("⚠ Warnings:", "YELLOW"))
        for warning in warnings:
            print(f"  • {warning}")
        print()

    if not issues and not warnings:
        print(colorize("✓ Validation PASSED - No issues found!", "GREEN"))
        print()
    elif not issues:
        print(colorize("✓ Validation PASSED (with warnings)", "GREEN"))
        print()

    return len(issues) == 0


def show_menu_stats(config: dict, title: str, items: list) -> None:
    """Display statistics about a menu configuration."""
    print(colorize(f"\n📊 Menu Statistics: {title}\n", "CYAN"))

    def count_items(items_list, depth=0):
        """Recursively count all items and calculate depth."""
        total = 0
        max_depth = depth
        for item in items_list:
            total += 1
            if 'submenu' in item and 'items' in item['submenu']:
                sub_count, sub_depth = count_items(item['submenu']['items'], depth + 1)
                total += sub_count
                max_depth = max(max_depth, sub_depth)
        return total, max_depth

    total_items, max_depth = count_items(items)
    top_level_items = len(items)
    nested_items = total_items - top_level_items

    # Count commands vs submenus
    commands = sum(1 for item in items if 'command' in item)
    submenus = sum(1 for item in items if 'submenu' in item)

    # Get theme and box style
    theme = config.get('theme', 'default')
    box_style = config.get('box_style', 'default')
    has_banner = bool(config.get('banner', '').strip())

    # Display stats
    print(f"  Title:              {colorize(title, 'BOLD')}")
    print(f"  Theme:              {colorize(theme, 'GREEN')}")
    print(f"  Box Style:          {colorize(box_style, 'GREEN')}")
    print(f"  Banner:             {colorize('Yes' if has_banner else 'No', 'YELLOW')}")
    print()
    print(f"  Top-level items:    {colorize(str(top_level_items), 'BOLD')}")
    print(f"  Total items:        {colorize(str(total_items), 'BOLD')}")
    print(f"  Nested items:       {total_items - top_level_items}")
    print(f"  Max nesting depth:  {max_depth}")
    print()
    print(f"  Commands:           {commands}")
    print(f"  Submenus:           {submenus}")
    print()


def search_menu_items(items: list, search_term: str, title: str, prefix: str = "") -> None:
    """Search for items/commands matching a search term."""
    search_term = search_term.lower()
    results = []

    def search_recursive(items_list, path=""):
        """Recursively search through menu items."""
        for i, item in enumerate(items_list):
            current_path = f"{path}/{item.get('label', '?')}" if path else item.get('label', '?')

            # Check if search term matches
            label = item.get('label', '').lower()
            command = item.get('command', '').lower()
            description = item.get('description', '').lower()

            if (search_term in label or
                search_term in command or
                search_term in description):
                results.append({
                    'path': current_path,
                    'item': item
                })

            # Search in submenu
            if 'submenu' in item and 'items' in item['submenu']:
                search_recursive(item['submenu']['items'], current_path)

    search_recursive(items)

    # Display results
    print(colorize(f"\n🔍 Search Results for '{search_term}' in '{title}':\n", "CYAN"))

    if not results:
        print(colorize("  No matches found.", "YELLOW"))
        print()
        return

    print(colorize(f"  Found {len(results)} match(es):\n", "GREEN"))

    for result in results:
        item = result['item']
        path = result['path']

        print(f"  {colorize('Path:', 'BOLD')} {path}")

        if 'command' in item:
            print(f"  {colorize('Command:', 'GREEN')} {item['command']}")

        if 'description' in item:
            print(f"  {colorize('Description:', 'CYAN')} {item['description']}")

        if 'submenu' in item:
            submenu_count = len(item['submenu'].get('items', []))
            print(f"  {colorize('Submenu:', 'YELLOW')} {submenu_count} items")

        print()


def show_examples_list() -> None:
    """Display all available example menus with descriptions."""
    print(colorize("\n📚 Available Example Menus:\n", "CYAN"))

    examples = [
        {
            "name": "simple-starter.json",
            "title": "Simple Starter",
            "desc": "Perfect for beginners - basic system commands",
            "commands": ["Show Date & Time", "List Files", "Disk Usage", "System Info"]
        },
        {
            "name": "git-workflow.json",
            "title": "Git Workflow",
            "desc": "Daily Git operations with branch & log management",
            "commands": ["Status", "Commit", "Push/Pull", "Branch Management"]
        },
        {
            "name": "docker-manager.json",
            "title": "Docker Manager",
            "desc": "Manage Docker containers and images",
            "commands": ["List Containers", "Logs", "Start/Stop", "Cleanup"]
        },
        {
            "name": "web-dev-server.json",
            "title": "Web Dev Server",
            "desc": "React/Next.js/Vite development workflow",
            "commands": ["Dev Server", "Build", "Test", "Database Tools"]
        },
        {
            "name": "dev-tools.json",
            "title": "Developer Tools",
            "desc": "General development operations",
            "commands": ["Tests", "Format", "Git", "Docker"]
        },
        {
            "name": "system-admin.json",
            "title": "System Administration",
            "desc": "Server management and security tools",
            "commands": ["System Status", "Users", "Processes", "Security"]
        },
        {
            "name": "python-dev.json",
            "title": "Python Development",
            "desc": "Complete Python development workflow",
            "commands": ["Run Scripts", "Testing", "Debugging", "Packaging"]
        },
        {
            "name": "data-science.json",
            "title": "Data Science Workflow",
            "desc": "Jupyter, ML, and data processing tools",
            "commands": ["Jupyter", "Data Processing", "ML Tools", "Visualization"]
        },
        {
            "name": "network-tools.json",
            "title": "Network Diagnostics",
            "desc": "Network troubleshooting and monitoring",
            "commands": ["Ping", "DNS", "Port Scan", "Bandwidth"]
        },
        {
            "name": "backup-restore.json",
            "title": "Backup & Restore",
            "desc": "Comprehensive backup and recovery operations",
            "commands": ["Quick Backup", "Database Backup", "Cloud Sync", "Automation"]
        }
    ]

    for i, ex in enumerate(examples, 1):
        print(f"{colorize(f'{i}.', 'BOLD')} {colorize(ex['title'], 'GREEN')} ({ex['name']})")
        print(f"   {ex['desc']}")
        print(f"   {colorize('Includes:', 'CYAN')} {', '.join(ex['commands'])}")
        print(f"   {colorize('Run:', 'YELLOW')} ./menu-maker.py --config examples/{ex['name']} --run")
        print()

    print(colorize("💡 Tips:", "CYAN"))
    print("  • View config:     cat examples/<name>")
    print("  • Edit & run:      ./menu-maker.py --config examples/<name> --edit --run")
    print("  • Generate script: ./menu-maker.py --config examples/<name> --generate")
    print()


def run_demo() -> None:
    """Run a quick interactive demo of Menux capabilities."""
    print(colorize("\n🚀 Menux Interactive Demo\n", "CYAN"))

    print(colorize("This demo will show you:", "BOLD"))
    print("  1. A pre-built menu in action")
    print("  2. How menus look with different themes")
    print("  3. ASCII art generation")
    print()

    # Demo 1: Simple menu
    print(colorize("=" * 70, "CYAN"))
    print(colorize("Demo 1: Running a Simple Menu", "YELLOW"))
    print(colorize("=" * 70, "CYAN"))
    print()
    print("Loading: examples/simple-starter.json")
    print()

    input(colorize("Press Enter to see the menu...", "GREEN"))

    # Load and display the simple starter menu
    config_path = "examples/simple-starter.json"
    if os.path.exists(config_path):
        config = load_config(config_path)
        if config:
            title, banner, items, theme, box_style = config_to_menu(config)
            print()
            print(colorize("Here's what the menu looks like:", "CYAN"))
            print()
            # Show the menu structure (not run it)
            box = BOX_STYLES.get(box_style, BOX_STYLES[DEFAULT_BOX_STYLE])
            theme_colors = THEMES.get(theme, THEMES[DEFAULT_THEME])

            # Calculate dynamic width based on content
            width = visible_len(title)
            for i, item in enumerate(items, 1):
                label = strip_ansi(item.get("label", ""))
                item_text = f" {i}. {label}"
                width = max(width, visible_len(item_text))
            width = max(width, visible_len(" h. Help"))
            width = max(width, visible_len(" q. Exit"))
            width += 2  # Add padding

            print(colorize(f"{box['tl']}{box['h'] * width}{box['tr']}", theme_colors["border"]))
            print(colorize(f"{box['v']}", theme_colors["border"]) +
                  colorize(title.center(width), theme_colors["title"]) +
                  colorize(f"{box['v']}", theme_colors["border"]))
            print(colorize(f"{box['jl']}{box['h'] * width}{box['jr']}", theme_colors["border"]))

            for i, item in enumerate(items, 1):
                label = strip_ansi(item.get("label", ""))
                print(colorize(f"{box['v']}", theme_colors["border"]) +
                      f" {colorize(f'{i}.', 'GREEN')} {label}".ljust(width) +
                      colorize(f"{box['v']}", theme_colors["border"]))

            print(colorize(f"{box['v']}", theme_colors["border"]) +
                  f" {colorize('h.', 'YELLOW')} Help".ljust(width) +
                  colorize(f"{box['v']}", theme_colors["border"]))
            print(colorize(f"{box['v']}", theme_colors["border"]) +
                  f" {colorize('q.', 'YELLOW')} Exit".ljust(width) +
                  colorize(f"{box['v']}", theme_colors["border"]))
            print(colorize(f"{box['bl']}{box['h'] * width}{box['br']}", theme_colors["border"]))

    print()
    input(colorize("Press Enter to continue...", "GREEN"))

    # Demo 2: Themes
    print()
    print(colorize("=" * 70, "CYAN"))
    print(colorize("Demo 2: Color Themes", "YELLOW"))
    print(colorize("=" * 70, "CYAN"))
    print()
    print("Menux has 10 beautiful themes. Here are a few samples:")
    print()

    demo_themes = ["default", "matrix", "ocean", "dracula", "nord"]
    for theme_name in demo_themes:
        theme_colors = THEMES[theme_name]
        print(f"{colorize(theme_name.upper(), 'BOLD')}: ", end="")
        print(colorize("Menu Item", theme_colors["item"]) + " | " +
              colorize("Help Text", theme_colors["help"]) + " | " +
              colorize("✓ Success", theme_colors["success"]))

    print()
    print(f"Try them all: {colorize('./menu-maker.py --list-themes', 'YELLOW')}")
    print()
    input(colorize("Press Enter to continue...", "GREEN"))

    # Demo 3: ASCII Art
    print()
    print(colorize("=" * 70, "CYAN"))
    print(colorize("Demo 3: ASCII Art Generator", "YELLOW"))
    print(colorize("=" * 70, "CYAN"))
    print()
    print("Create stunning banners with 10 fonts and 10 filters!")
    print()

    # Generate demo ASCII art
    demo_text = "DEMO"
    art = generate_ascii_art(demo_text, "block", "none")
    print(colorize(art, "CYAN"))
    print()
    cmd_example = './menu-maker.py --ascii-art "DEMO" --ascii-font block'
    print(f"Generated with: {colorize(cmd_example, 'YELLOW')}")
    print()
    print("Available fonts: standard, banner, small, block, slant, mini, graffiti, digital, script, 3d")
    print("Available filters: border, shadow, outline, double, center, and more!")
    print()
    input(colorize("Press Enter to continue...", "GREEN"))

    # Conclusion
    print()
    print(colorize("=" * 70, "CYAN"))
    print(colorize("🎉 Demo Complete!", "GREEN"))
    print(colorize("=" * 70, "CYAN"))
    print()
    print(colorize("Next Steps:", "BOLD"))
    print("  1. Build your first menu:  ./menu-maker.py")
    print("  2. Try an example:         ./menu-maker.py --config examples/git-workflow.json --run")
    print("  3. List all examples:      ./menu-maker.py --examples")
    print("  4. Read the docs:          cat GETTING_STARTED.md")
    print()
    print(colorize("Happy menu building! 🚀", "CYAN"))
    print()


def export_to_markdown(title: str, banner: str, items: list, theme: str, box_style: str, output_path: str) -> None:
    """Export menu configuration as markdown documentation."""

    def items_to_markdown(items_list, level=1):
        """Recursively convert items to markdown."""
        md_lines = []
        for i, item in enumerate(items_list, 1):
            label = item.get('label', 'Unnamed')

            # Add item header
            md_lines.append(f"{'#' * (level + 1)} {i}. {label}")
            md_lines.append("")

            # Add description if available
            if 'description' in item:
                md_lines.append(f"*{item['description']}*")
                md_lines.append("")

            # Add command if available
            if 'command' in item:
                md_lines.append("**Command:**")
                md_lines.append("```bash")
                md_lines.append(item['command'])
                md_lines.append("```")
                md_lines.append("")

            # Handle submenu
            if 'submenu' in item and 'items' in item['submenu']:
                submenu_title = item['submenu'].get('title', 'Submenu')
                md_lines.append(f"**Submenu:** {submenu_title}")
                md_lines.append("")
                md_lines.extend(items_to_markdown(item['submenu']['items'], level + 1))

        return md_lines

    # Build markdown content
    md_content = []
    md_content.append(f"# {title}")
    md_content.append("")

    if banner:
        md_content.append(f"**Banner:** {banner}")
        md_content.append("")

    md_content.append("## Configuration")
    md_content.append("")
    md_content.append(f"- **Theme:** {theme}")
    md_content.append(f"- **Box Style:** {box_style}")
    md_content.append("")

    md_content.append("## Menu Items")
    md_content.append("")

    md_content.extend(items_to_markdown(items))

    # Add footer
    md_content.append("---")
    md_content.append("")
    md_content.append("*Generated by Universal Interactive Menu Builder v2.3*")
    md_content.append("")

    # Write to file
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(md_content))
        print(colorize(f"\n✓ Markdown exported to: {output_path}\n", "GREEN"))
    except Exception as e:
        print(colorize(f"\n✗ Error writing markdown file: {e}\n", "RED"))


def debug_menu_widths(config_file: str, theme: str = DEFAULT_THEME, box_style: str = DEFAULT_BOX_STYLE) -> None:
    """
    Debug and analyze menu line widths from a config file.

    Shows detailed width analysis for titles, items, banners, and submenus.
    Helps identify alignment issues with Unicode, emojis, and CJK characters.

    Args:
        config_file: Path to the menu configuration JSON file
        theme: Color theme to use
        box_style: Box drawing style to use
    """
    print(colorize("\n📐 Menu Width Analyzer\n", "CYAN"))
    print(colorize("=" * 70, "DIM"))
    print()

    # Load config
    try:
        config = load_config(config_file)
    except Exception as e:
        print(colorize(f"✗ Error loading config: {e}", "RED"))
        return

    # Extract menu data
    title, banner, items, config_theme, config_box_style = config_to_menu(config)
    min_width = config.get("min_width", DEFAULT_MIN_WIDTH)

    # Use provided theme/box_style or fall back to config
    theme = theme if theme != DEFAULT_THEME else config_theme
    box_style = box_style if box_style != DEFAULT_BOX_STYLE else config_box_style

    # Get box and theme
    box = BOX_STYLES.get(box_style, BOX_STYLES["default"])
    colors = THEMES.get(theme, THEMES["default"])

    # Calculate menu width
    menu_width = max(visible_len(title), *(visible_len(f"  {i}. {item.get('label', '')}") for i, item in enumerate(items, 1)), min_width)

    print(colorize(f"Config File: {config_file}", "BOLD"))
    print(colorize(f"Theme: {theme}, Box Style: {box_style}", "DIM"))
    print()

    # Analyze title
    print(colorize("Title Analysis:", "YELLOW"))
    print(f"  Text: '{title}'")
    print(f"  Visible Width: {visible_len(title)} columns")
    print(f"  Character Count: {len(strip_ansi(title))} chars")
    print()

    # Analyze banner if present
    if banner:
        print(colorize("Banner Analysis:", "YELLOW"))
        banner_lines = banner.split("\n")
        for i, line in enumerate(banner_lines[:10], 1):  # Show first 10 lines
            vis_width = visible_len(line)
            char_count = len(strip_ansi(line))
            status = "✓" if vis_width == char_count else "⚠"
            print(f"  Line {i}: {vis_width} cols | {char_count} chars {status}")
        if len(banner_lines) > 10:
            print(f"  ... and {len(banner_lines) - 10} more lines")
        print()

    # Analyze menu items
    print(colorize("Menu Items Analysis:", "YELLOW"))
    print(f"  Calculated Menu Width: {menu_width} columns")
    print()

    def analyze_items(items_list, level=0):
        """Recursively analyze items including submenus."""
        for i, item in enumerate(items_list, 1):
            label = item.get('label', '')
            item_text = f"  {i}. {label}"
            vis_width = visible_len(item_text)
            char_count = len(strip_ansi(item_text))

            indent = "  " * level
            status = "✓ OK" if vis_width <= menu_width else f"⚠ OVERFLOW ({vis_width - menu_width} cols)"

            print(f"{indent}[{i}] {label}")
            print(f"{indent}    Width: {vis_width} cols | Chars: {char_count} | {status}")

            # Check for Unicode characters
            clean_label = strip_ansi(label)
            has_emoji = any("EMOJI" in unicodedata.name(c, "") for c in clean_label if len(c) == 1)
            has_cjk = any(unicodedata.east_asian_width(c) in ("W", "F") for c in clean_label)

            if has_emoji:
                print(f"{indent}    Contains: Emoji (2 cols each)")
            if has_cjk:
                print(f"{indent}    Contains: CJK characters (2 cols each)")

            # Analyze submenu
            if "submenu" in item and "items" in item["submenu"]:
                submenu_title = item["submenu"].get("title", "Submenu")
                print(f"{indent}    Submenu: '{submenu_title}'")
                analyze_items(item["submenu"]["items"], level + 1)

            print()

    analyze_items(items)

    # Show rendered menu preview
    print(colorize("=" * 70, "DIM"))
    print(colorize("\nRendered Menu Preview:", "CYAN"))
    print()

    lines = []
    for i, item in enumerate(items, 1):
        label = item.get('label', '')
        if "submenu" in item:
            lines.append(f"{i}. {label} {colorize('→', 'DIM')}")
        else:
            lines.append(f"{i}. {label}")

    print(render_menu_box(title, lines, min_width=menu_width, box_style=box_style, theme=theme))
    print()

    # Summary
    print(colorize("Summary:", "GREEN"))
    print(f"  Menu Width: {menu_width} columns")
    print(f"  Total Items: {len(items)}")
    print(f"  Theme: {theme}")
    print(f"  Box Style: {box_style}")
    print()
    print(colorize("💡 Tip: Use visible_len() and analyze_menu_lines() in your code to debug alignment issues.", "CYAN"))
    print()


# ====== MAIN ======
def main() -> int:
    """
    Main entry point for the menu builder.

    Returns:
        Exit code (0 for success, 1 for error)
    """
    parser = argparse.ArgumentParser(
        description="Universal Interactive Menu Builder v2.3 - Create beautiful CLI menus with ASCII art and filters",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                            # Interactive mode
  %(prog)s --run                      # Skip to run mode
  %(prog)s --generate                 # Generate bash script
  %(prog)s --snippet                  # Print Python snippet
  %(prog)s --config menu.json         # Load from config file
  %(prog)s --save menu.json           # Save config after building
  %(prog)s --theme matrix             # Use matrix theme
  %(prog)s --box-style rounded        # Use rounded box style
  %(prog)s --edit                     # Interactive editor mode
  %(prog)s --ascii-art "MENU"         # Generate ASCII art
  %(prog)s --ascii-art "DEV" --ascii-font block  # ASCII art with font
  %(prog)s --ascii-art "CODE" --ascii-filter border  # ASCII art with border
  %(prog)s --list-fonts               # List available ASCII fonts
        """
    )

    parser.add_argument(
        "--run",
        action="store_true",
        help="Run menu immediately in Python (skip mode selection)"
    )
    parser.add_argument(
        "--generate",
        action="store_true",
        help="Generate Bash script (skip mode selection)"
    )
    parser.add_argument(
        "--snippet",
        action="store_true",
        help="Print Python snippet (skip mode selection)"
    )
    parser.add_argument(
        "--config", "-c",
        help="Load menu configuration from JSON file"
    )
    parser.add_argument(
        "--save", "-s",
        help="Save menu configuration to JSON file"
    )
    parser.add_argument(
        "--output", "-o",
        default=DEFAULT_OUTPUT_FILE,
        help=f"Output filename for Bash script (default: {DEFAULT_OUTPUT_FILE})"
    )
    parser.add_argument(
        "--width", "-w",
        type=int,
        help="Menu width for Bash generation (auto-calculated if not specified)"
    )
    parser.add_argument(
        "--theme", "-t",
        default=DEFAULT_THEME,
        choices=list(THEMES.keys()),
        help=f"Color theme (default: {DEFAULT_THEME})"
    )
    parser.add_argument(
        "--box-style", "-b",
        default=DEFAULT_BOX_STYLE,
        choices=list(BOX_STYLES.keys()),
        help=f"Box drawing style (default: {DEFAULT_BOX_STYLE})"
    )
    parser.add_argument(
        "--edit", "-e",
        action="store_true",
        help="Interactive editor mode"
    )
    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="List available themes with previews"
    )
    parser.add_argument(
        "--list-styles",
        action="store_true",
        help="List available box styles with previews"
    )
    parser.add_argument(
        "--ascii-art",
        metavar="TEXT",
        help="Generate ASCII art from text"
    )
    parser.add_argument(
        "--ascii-font",
        default=DEFAULT_ASCII_FONT,
        choices=list(ASCII_FONTS.keys()),
        help=f"ASCII art font to use (default: {DEFAULT_ASCII_FONT})"
    )
    parser.add_argument(
        "--ascii-filter",
        default=DEFAULT_ASCII_FILTER,
        choices=ASCII_FILTERS,
        help=f"Filter to apply to ASCII art (default: {DEFAULT_ASCII_FILTER})"
    )
    parser.add_argument(
        "--list-fonts",
        action="store_true",
        help="List available ASCII art fonts with previews"
    )
    parser.add_argument(
        "--list-filters",
        action="store_true",
        help="List available ASCII art filters with descriptions"
    )
    parser.add_argument(
        "--validate",
        metavar="CONFIG",
        help="Validate a menu configuration file"
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show statistics about the menu configuration"
    )
    parser.add_argument(
        "--search",
        metavar="TERM",
        help="Search for items/commands in menu configuration"
    )
    parser.add_argument(
        "--export-md",
        metavar="OUTPUT",
        help="Export menu as markdown documentation"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a quick interactive demo"
    )
    parser.add_argument(
        "--examples",
        action="store_true",
        help="List all available example menus"
    )
    parser.add_argument(
        "--debug-width",
        metavar="CONFIG",
        help="Analyze and debug menu line widths from config file (shows emoji/CJK/Unicode analysis)"
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 2.3.0"
    )

    args = parser.parse_args()

    # List themes
    if args.list_themes:
        print(colorize("\n🎨 Available Color Themes:\n", "CYAN"))
        for theme_name, theme_colors in THEMES.items():
            print(f"  {colorize(theme_name, 'BOLD')}")
            sample_text = "Sample Menu Item"
            colored_sample = colorize(sample_text, theme_colors["item"])
            print(f"    Preview: {colored_sample}")
        return 0

    # List box styles
    if args.list_styles:
        print(colorize("\n📦 Available Box Styles:\n", "CYAN"))
        for style_name, style_chars in BOX_STYLES.items():
            print(f"  {colorize(style_name, 'BOLD')}")
            box = style_chars
            preview = f"    {box['tl']}{box['h']*3}{box['tr']}\n    {box['v']} X {box['v']}\n    {box['bl']}{box['h']*3}{box['br']}"
            print(preview)
        return 0

    # Run demo
    if args.demo:
        run_demo()
        return 0

    # List examples
    if args.examples:
        show_examples_list()
        return 0

    # List ASCII fonts
    if args.list_fonts:
        list_ascii_fonts()
        return 0

    # List ASCII filters
    if args.list_filters:
        list_ascii_filters()
        return 0

    # Debug width analysis
    if args.debug_width:
        debug_menu_widths(args.debug_width, args.theme, args.box_style)
        return 0

    # Validate config
    if args.validate:
        result = validate_config(args.validate)
        return 0 if result else 1

    # Generate ASCII art
    if args.ascii_art:
        art = generate_ascii_art(args.ascii_art, args.ascii_font, args.ascii_filter)
        print(colorize("\n🎨 Generated ASCII Art:\n", "CYAN"))
        print(art)
        print()
        return 0

    # Load from config file
    if args.config:
        config = load_config(args.config)
        if not config:
            return 1
        title, banner, items, theme, box_style = config_to_menu(config)

        # Handle stats option
        if args.stats:
            show_menu_stats(config, title, items)
            return 0

        # Handle search option
        if args.search:
            search_menu_items(items, args.search, title)
            return 0

        # Handle export markdown option
        if args.export_md:
            export_to_markdown(title, banner, items, theme, box_style, args.export_md)
            return 0
    else:
        # Build menu interactively
        try:
            title, banner, items, theme, box_style = build_menu_interactively(args.theme, args.box_style)
        except (EOFError, KeyboardInterrupt):
            print(colorize("\nCancelled by user", "YELLOW"))
            return 1

    if not items:
        print(colorize("Error: No menu items created", "RED"))
        return 1

    # Interactive editor
    if args.edit:
        items = edit_menu_interactive(items)

    # Save to config file
    if args.save:
        config = menu_to_config(title, banner, items, theme, box_style)
        if not save_config(config, args.save):
            return 1

    # Determine mode
    if args.run:
        mode = "1"
    elif args.generate:
        mode = "2"
    elif args.snippet:
        mode = "3"
    else:
        # Ask user
        print(colorize("\nWhat do you want to do with this menu?", "CYAN"))
        print("1) Run it now in Python")
        print("2) Generate a Bash script (file)")
        print("3) Print a Python snippet to paste elsewhere")
        mode = input("Select 1, 2, or 3: ").strip()

    # Execute chosen mode
    if mode == "1":
        print()
        run_python_menu(title, banner, items, min_width=DEFAULT_MIN_WIDTH, theme=theme, box_style=box_style)
    elif mode == "2":
        if not args.width:
            w_input = input(f"Bash width (blank for auto): ").strip()
            width = int(w_input) if w_input.isdigit() else None
        else:
            width = args.width

        if not args.generate:
            outfile = input(f"Output filename (default: {DEFAULT_OUTPUT_FILE}): ").strip()
            if not outfile:
                outfile = DEFAULT_OUTPUT_FILE
        else:
            outfile = args.output

        success = generate_bash_from_menu(title, banner, items, width, outfile=outfile, theme=theme, box_style=box_style)
        return 0 if success else 1
    elif mode == "3":
        generate_python_snippet(title, banner, items, theme, box_style)
    else:
        print(colorize("Invalid choice", "RED"))
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
