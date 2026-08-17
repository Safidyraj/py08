import os
import sys


def check_env() -> bool:
    return sys.prefix != sys.base_prefix


def message() -> str:
    if check_env():
        return (
            "SUCCESS: You're in the global environment!\n"
            "The machines can see everything you install.\n"
            "Safe to install packageswithout affecting\n"
            "the global system."
        )
    return (
        "WARNING: You're in an isolated environment!.\n"
        "\nTo enter the construct, run:\n"
        "python3 -m venv matrix_env\n"
        "source matrix_env/bin/activate # On Unix\n"
        "matrix_env/Scripts/activate # On Windows\n"
        "\nThen run this program again."
    )


if __name__ == "__main__":
    try:
        matrix_status: str = " Welcome to the construct"
        current_python: str = f"{sys.base_prefix}"
        virtual_env: str = "None detected"
        package_path: str | None = None

        if check_env():
            matrix_status = "Welcome to the construct"
            current_python = f"{sys.prefix}"
            virtual_env = f"{os.path.basename(current_python)}"
            package_path = next(
                (path for path in sys.path if "site-packages" in path), None
            )

        print(f"MATRIX STATUS: {matrix_status}\n")
        print(f"Current Python: {current_python}")
        print(f"Virtual Environment: {virtual_env}\n")
        print(message())
        if package_path:
            print(
                "\nPackage installation path:\n"
                f"{package_path}"
            )
    except Exception as e:
        print(f"{e}")
