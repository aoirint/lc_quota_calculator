import asyncio
import logging
from argparse import ArgumentParser, Namespace
from pathlib import Path

logger = logging.getLogger("lc_quota_calculator")


async def execute_cli(
    input_file: Path,
) -> None:
    logger.info("Hello from LC Quota Calculator!")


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
