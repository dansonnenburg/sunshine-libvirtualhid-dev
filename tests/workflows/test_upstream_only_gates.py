"""Upstream-only publishing workflows must not run in forks (pytest + PyYAML)."""
from pathlib import Path

import pytest
import yaml

WF = Path(__file__).resolve().parents[2] / ".github" / "workflows"
GATED = [
    "_release-notifier", "_top-issues", "_update-changelog", "_update-docs",
    "_update-flathub-repo", "_update-homebrew-repo", "_update-pacman-repo",
    "_update-winget-repo", "localize",
]


@pytest.mark.parametrize("name", GATED)
def test_every_job_gated_on_upstream_owner(name):
    doc = yaml.safe_load((WF / f"{name}.yml").read_text(encoding="utf-8"))
    assert doc["jobs"], name
    for job, spec in doc["jobs"].items():
        assert "github.repository_owner == 'LizardByte'" in str(spec.get("if", "")), f"{name}:{job}"
