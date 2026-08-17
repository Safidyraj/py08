import importlib.metadata as metadata
import sys
from typing import Any


def check_dependencies() -> dict[str, tuple[bool, str]]:
    dependencies: dict[str, str] = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready",
    }
    status: dict[str, tuple[bool, str]] = {}
    for package, description in dependencies.items():
        try:
            version = metadata.version(package)
            print(f"[OK] {package} ({version}) - {description}")
            status[package] = (True, version)
        except metadata.PackageNotFoundError:
            status[package] = (False, "not installed")
            print(f"[MISSING] {package} - not installed")
    return status


def print_install_instructions(missing: list[str]) -> None:
    print("\nMissing dependencies detected:", ", ".join(missing))

    print("\nInstall with pip:")
    print("  pip install -r requirements.txt")
    print("  python3 loading.py")

    print("\nInstall with Poetry:")
    print("  poetry install")
    print("  poetry run python loading.py")


def compare_pip_poetry(
    status: dict[str, tuple[bool, str]],
) -> None:
    """
    Show a side-by-side comparison of pip vs Poetry dependency
    management.
    """
    print("\n" + "=" * 64)
    print("PIP vs POETRY - Dependency Management Comparison")
    print("=" * 64)

    print("pip:")
    print("  - Dependencies listed in requirements.txt (often unpinned).")
    print("  - No built-in lock file: resolved versions can drift between")
    print("    installs unless you freeze them manually (pip freeze).")
    print("Poetry:")
    print("  - Dependencies declared in pyproject.toml.")
    print("  - poetry.lock pins exact versions + hashes for every install,")
    print("    giving fully reproducible environments across machines.")
    print("=" * 64 + "\n")


def analyze_matrix_data(n_points: int = 1000) -> Any:
    import numpy as np
    import pandas as pd

    rng = np.random.default_rng(seed=42)

    time = np.arange(n_points)
    signal = rng.normal(loc=0.0, scale=1.0, size=n_points).cumsum()
    noise = rng.normal(loc=0.0, scale=0.5, size=n_points)
    matrix_values = signal + noise

    df = pd.DataFrame(
        {
            "time": time,
            "signal": signal,
            "noise": noise,
            "matrix_value": matrix_values,
        }
    )
    return df


def generate_visualization(df: Any,
                           output_path: str = "matrix_analysis.png") -> str:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    print("Generating visualization...")

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(df["time"], df["matrix_value"], color="blue", linewidth=0.8)
    ax.set_title("Matrix Data Stream")
    ax.set_xlabel("Time")
    ax.set_ylabel("Value")

    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)
    return output_path


def main() -> int:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    status = check_dependencies()

    missing = [pkg for pkg, (ok, _) in status.items() if not ok]
    if missing:
        print_install_instructions(missing)
        return 1

    compare_pip_poetry(status)

    print("Analyzing Matrix data...")
    df = analyze_matrix_data(1000)

    output_path = generate_visualization(df)

    print(f"\nAnalysis complete!\nResults saved to: {output_path}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(e)
