import asyncio
import logging
import math
from argparse import ArgumentParser, Namespace
from pathlib import Path

logger = logging.getLogger("lc_quota_calculator")


def load_random_values_from_file(file: Path) -> list[float]:
    """
    Load random values from a line-break text file.

    Args:
        file (Path): Path to the input file containing random values.

    Returns:
        list[float]: List of random float values.
    """
    values: list[float] = []

    with file.open(mode="r", encoding="utf-8") as fp:
        for line in fp:
            if not line.strip():
                continue

            values.append(float(line.strip()))

    return values


async def execute_cli(
    input_file: Path,
) -> None:
    # Load random values from line-break text file
    random_values = load_random_values_from_file(file=input_file)

    logger.info(f"Loaded {len(random_values)} random values from {input_file}")

    quotas = [130]
    for iteration, random_value in enumerate(random_values, start=1):
        delta_quota = 100 * (1 + iteration**2 / 16) * (1 + random_value)

        quota = quotas[-1] + math.floor(delta_quota)
        quotas.append(quota)

    # Print the quotas for each iteration
    for quota in quotas:
        print(f"{quota:<17}")


async def handle_cli(args: Namespace) -> None:
    input_file_string: str = args.input_file

    input_file = Path(input_file_string)

    await execute_cli(
        input_file=input_file,
    )


async def main() -> None:
    """
    Main function
    """

    parser = ArgumentParser()
    parser.add_argument(
        "-i",
        "--input_file",
        type=str,
        help="Path to the input file containing random values for each iteration.",
        required=True,
    )
    parser.set_defaults(func=handle_cli)

    args = parser.parse_args()

    if hasattr(args, "func"):
        if asyncio.iscoroutinefunction(args.func):
            await args.func(args)
        elif callable(args.func):
            args.func(args)
        else:
            raise ValueError("The specified function is not callable or coroutine.")
    else:
        raise ValueError("No function specified in the arguments.")


if __name__ == "__main__":
    asyncio.run(main())
