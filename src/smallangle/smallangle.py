import click
import numpy as np
import pandas as pd
from numpy import pi


@click.group()
def cmd_group():
    pass


@cmd_group.command()
@click.option(
    "-n",
    "--number",
    default=10,
    help="Number of steps between sin(0) --> sin(2π).",
    show_default=True,
    type=int,
)
def sin(number):
    """Outputs sin(number) in radial."""
    x = np.linspace(0, 2 * pi, number)
    df = pd.DataFrame({"x": x, "sin (x)": np.sin(x)})
    print(df)


@cmd_group.command()
@click.option(
    "-n",
    "--number",
    default=10,
    help="Number of steps between tan(0) --> tan(2π).",
    show_default=True,
)
def tan(number):
    """Outputs tan(number) in radial."""
    x = np.linspace(0, 2 * pi, number)
    df = pd.DataFrame({"x": x, "tan (x)": np.tan(x)})
    print(df)


if __name__ == "__main__":
    sin(10)
