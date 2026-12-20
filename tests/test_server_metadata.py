"""Server identity and error metadata point at the real project."""

from unittest.mock import patch

import jankins
from jankins.errors import JankinsError
from jankins.server import JankinsServer

REPO_URL = "https://github.com/thecturner/jankins"


def test_server_reports_package_version(test_config):
    """serverInfo.version must track the installed package version."""
    with patch("jankins.server.JenkinsAdapter"):
        server = JankinsServer(test_config)

    assert server.mcp_server.version == jankins.__version__


def test_default_docs_url_points_at_project_repo():
    """Error payloads must link to this repository, not a placeholder."""
    error = JankinsError("boom")

    assert error.docs_url.startswith(REPO_URL)
    assert "your-org" not in error.docs_url
