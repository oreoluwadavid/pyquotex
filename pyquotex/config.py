import os
import sys
import json
import configparser
from pathlib import Path

USER_AGENT = "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/119.0"

base_dir = Path.cwd()
config_path = Path(os.path.join(base_dir, "settings/config.ini"))
config = configparser.ConfigParser(interpolation=None)


def credentials():
    email = os.environ.get('QUOTEX_EMAIL')
    password = os.environ.get('QUOTEX_PASSWORD')
    if email and password:
        return email, password

    if not config_path.exists():
        config_path.parent.mkdir(exist_ok=True, parents=True)
        try:
            email_input = input('Enter your account email: ')
            password_input = input('Enter your account password: ')
            text_settings = (
                f"[settings]\n"
                f"email={email_input}\n"
                f"password={password_input}\n"
            )
            config_path.write_text(text_settings)
        except EOFError:
            print("To run in non-interactive mode, please set QUOTEX_EMAIL and QUOTEX_PASSWORD environment variables.", file=sys.stderr)
            sys.exit(1)

    config.read(config_path, encoding="utf-8")

    email = config.get("settings", "email", fallback=None)
    password = config.get("settings", "password", fallback=None)

    if not email or not password:
        print("Email and/or password not found in settings/config.ini and environment variables are not set.", file=sys.stderr)
        sys.exit(1)

    return email, password


def resource_path(relative_path: str | Path) -> Path:
    global base_dir
    """Get absolute path to resource, works for dev and for PyInstaller"""
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        base_dir = Path(sys._MEIPASS)
    return base_dir / relative_path


def load_session(user_agent):
    output_file = Path(
        resource_path(
            "session.json"
        )
    )
    if os.path.isfile(output_file):
        with open(output_file) as file:
            session_data = json.loads(
                file.read()
            )
    else:
        output_file.parent.mkdir(
            exist_ok=True,
            parents=True
        )
        session_dict = {
            "cookies": None,
            "token": None,
            "user_agent": user_agent
        }
        session_result = json.dumps(session_dict, indent=4)
        output_file.write_text(
            session_result
        )
        session_data = json.loads(
            session_result
        )
    return session_data


def update_session(session_data):
    output_file = Path(
        resource_path(
            "session.json"
        )
    )
    session_result = json.dumps(session_data, indent=4)
    output_file.write_text(
        session_result
    )
    session_data = json.loads(
        session_result
    )
    return session_data
