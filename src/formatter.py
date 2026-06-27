from collections import defaultdict


def process_branches(
    branches_source: list,
    active_branch_name: str | None,
    filter_str: str | None,
    config: dict,
) -> tuple[list[str], dict[str, list[str]], list[str]]:
    branch_groups = defaultdict(list)
    defaults, others = [], []

    c_active = config["colors"]["active_marker"]
    default_branches = set(config["default_branches"])

    for branch in sorted(branches_source, key=lambda b: b.name):
        branch_name = branch.name

        if filter_str and filter_str.lower() not in branch_name.lower():
            continue

        is_active = branch_name == active_branch_name
        prefix_marker = f"[{c_active}]* [/{c_active}]" if is_active else "  "

        clean_name = (
            branch_name.replace("origin/", "", 1)
            if branch_name.startswith("origin/")
            else branch_name
        )

        if "/" in clean_name:
            prefix, rest = clean_name.split("/", maxsplit=1)
            group_prefix = (
                f"origin/{prefix}" if branch_name.startswith("origin/") else prefix
            )
            branch_groups[group_prefix].append(f"{prefix_marker}{rest}")
        elif clean_name in default_branches:
            defaults.append(f"{prefix_marker}{branch_name}")
        else:
            others.append(f"{prefix_marker}{branch_name}")

    return defaults, branch_groups, others
