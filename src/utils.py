from pathlib import Path

from git import InvalidGitRepositoryError, Repo


def get_git_repo() -> Repo | None:
    try:
        return Repo(Path.cwd(), search_parent_directories=True)
    except InvalidGitRepositoryError:
        return None


def get_branches(repo: Repo, remotes_only: bool, all_branches: bool) -> list:
    has_origin = hasattr(repo.remotes, "origin")

    if remotes_only:
        return list(repo.remotes.origin.refs) if has_origin else []
    elif all_branches:
        remote_refs = list(repo.remotes.origin.refs) if has_origin else []
        return list(repo.branches) + remote_refs

    return list(repo.branches)


def get_active_branch_name(repo: Repo) -> str | None:
    try:
        return repo.active_branch.name
    except TypeError:
        return None
