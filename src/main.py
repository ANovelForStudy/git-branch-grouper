from rich import print
from typer import Argument, Exit, Option, Typer

from config import load_config
from formatter import process_branches
from utils import get_active_branch_name, get_branches, get_git_repo

app = Typer(help="Beautiful grouping of Git branches")


@app.command()
def main(
    filter_str: str | None = Argument(
        None,
        metavar="filter",
        help="Filter by branch name (substring)",
    ),
    remotes: bool = Option(
        False,
        "--remotes",
        "-r",
        help="Show only remote branches",
    ),
    all_branches: bool = Option(
        False,
        "--all",
        "-a",
        help="Show local and remote branches",
    ),
):
    config = load_config()
    repo = get_git_repo()

    if not repo:
        print("[red]Error: Not a Git repository[/red]")
        raise Exit(code=1)

    branches_source = get_branches(
        repo, remotes_only=remotes, all_branches=all_branches
    )
    active_branch_name = get_active_branch_name(repo)

    defaults, branch_groups, others = process_branches(
        branches_source, active_branch_name, filter_str, config
    )

    c_main_header = config["colors"]["system_groups"]["main"]
    c_other_header = config["colors"]["system_groups"]["other"]
    user_group_colors = config["colors"]["user_groups"]

    if defaults:
        print(f"[{c_main_header}]\\[main][/{c_main_header}]")
        for b in defaults:
            print(b)

        if config["output"]["format"] == "sparse":
            print()

    for group, branches in sorted(branch_groups.items()):
        pure_group = group.replace("origin/", "")

        group_color = user_group_colors.get(pure_group, "#ffffff")
        print(f"[{group_color}]\\[{group}][/{group_color}]")
        for b in branches:
            print(b)

        print(config["output"]["format"])

        if config["output"]["format"] == "sparse":
            print()

    if others:
        print(f"[{c_other_header}]\\[other][/{c_other_header}]")
        for b in others:
            print(b)


if __name__ == "__main__":
    app()
