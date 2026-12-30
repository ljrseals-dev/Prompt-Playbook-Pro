# CI integration inspection

**Current state:** NOT RUN for workflows; no CI integration claimed.

The PR branch recursive Git tree contains no .github directory or workflow files. The main branch root tree contains only LICENSE, README.md, index.html and prompts; no workflow directory is present at the inspected main revision. No pull_request or push workflow runs were returned for PR head 8e4e10f92a3f3f4a23ee316050b8bda41799986d.

## Recommended isolated job

When a workflow is deliberately introduced, add a separate documentation-validation job on ubuntu-latest with checkout and the repository's supported Python version. It should run only standard-library checks:

    python -m unittest discover -s tests/unsloth -p "test_*.py" -v
    python -m py_compile tools/unsloth/host_qualification/inventory.py tools/unsloth/host_qualification/capture_openapi.py

Do not install dependencies, download models, use GPU runners, contact network services, or run live host/API/security tests. Pin actions to reviewed immutable SHAs under repository policy. Keep unrelated workflows unchanged.

No workflow file is added because the inspected repository has no existing workflow to extend. Workflow name, trigger, runner, run ID, exit code and logs remain unavailable until a workflow exists and actually runs.
