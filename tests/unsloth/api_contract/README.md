# OpenAPI contract checks

This package validates a captured OpenAPI document against a provider contract using only the Python standard library. It does not call a server and does not infer runtime cancellation, timeout, or job semantics from endpoint names.

The fixture in the test is synthetic and tests validator behavior only. A real capture must come from an explicitly configured loopback Studio URL using tools/unsloth/host_qualification/capture_openapi.py. The capture utility rejects non-loopback hosts and redirects.

Run:

    python -m unittest tests.unsloth.api_contract.test_openapi_contract -v

No captured Studio schema is included. API acceptance remains NOT AVAILABLE — NO LOCAL INSTANCE PROVIDED.
