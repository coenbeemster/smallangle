import click
import numpy as np
import pandas as pd
from numpy import pi


def sinus(number):
    x = np.linspace(0, 2 * pi, number)
    df = pd.DataFrame({"x": x, "sin (x)": np.sin(x)})
    print(df)


def tangens(number):
    x = np.linspace(0, 2 * pi, number)
    df = pd.DataFrame({"x": x, "tan (x)": np.tan(x)})
    print(df)


@click.group()
def cmd_group():
    pass


@cmd_group.command()
@click.argument("number", type=int)
@click.option("-n", "--with-manager", default="sin")
def sin(number, with_manager):
    if with_manager == "sin":
        sinus(number)
    else:
        print("Only sin or tan are supported by this application.")


@cmd_group.command()
@click.argument("number", type=int)
@click.option("-n", "--with-manager", default="tan")
def tan(number, with_manager):
    if with_manager == "tan":
        tangens(number)
    else:
        print("Only sin and tan are supported by this application.")


if __name__ == "__main__":
    cmd_group()
