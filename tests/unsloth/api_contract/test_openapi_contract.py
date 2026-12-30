"""Pure OpenAPI contract validation with synthetic fixtures; no network calls."""
import unittest


def _schema_for_media(content):
    for media in content.values():
        schema = media.get("schema")
        if isinstance(schema, dict):
            return schema
    return {}


def _resolve_local_ref(document, schema):
    if not isinstance(schema, dict):
        return {}
    reference = schema.get("$ref")
    if not isinstance(reference, str) or not reference.startswith("#/"):
        return schema
    current = document
    try:
        for segment in reference[2:].split("/"):
            segment = segment.replace("~1", "/").replace("~0", "~")
            current = current[segment]
    except (KeyError, TypeError):
        return {}
    return current if isinstance(current, dict) else {}


def _effective_security(document, operation):
    requirements = operation["security"] if "security" in operation else document.get("security")
    if not isinstance(requirements, list) or not requirements:
        return False, "security requirement is absent or explicitly empty"
    schemes = document.get("components", {}).get("securitySchemes", {})
    for requirement in requirements:
        if not isinstance(requirement, dict) or not requirement:
            return False, "security requirement contains no schemes"
        unknown = set(requirement) - set(schemes)
        if unknown:
            return False, f"security schemes are undefined: {sorted(unknown)}"
    return True, ""


def validate_openapi(document, contract):
    errors = []
    paths = document.get("paths")
    if not isinstance(paths, dict):
        return ["OpenAPI paths object missing"]
    for item in contract.get("operations", []):
        path, method = item["path"], item["method"].lower()
        if method not in {"get", "post", "put", "patch", "delete", "options", "head"}:
            errors.append(f"unsupported method {method}")
            continue
        path_item = paths.get(path, {})
        operation = path_item.get(method) if isinstance(path_item, dict) else None
        if operation is None:
            errors.append(f"missing operation {method.upper()} {path}")
            continue
        if item.get("request_schema"):
            schema = _resolve_local_ref(document, _schema_for_media(
                operation.get("requestBody", {}).get("content", {})
            ))
            if not schema:
                errors.append(f"request schema missing for {method.upper()} {path}")
            missing = set(item.get("request_properties", ())) - set(schema.get("properties", {}))
            if missing:
                errors.append(f"request properties missing for {method.upper()} {path}: {sorted(missing)}")
            missing_required = set(item.get("request_required", ())) - set(schema.get("required", ()))
            if missing_required:
                errors.append(f"request required fields missing for {method.upper()} {path}: {sorted(missing_required)}")
        responses = operation.get("responses", {})
        for status in item.get("response_statuses", []):
            if str(status) not in responses:
                errors.append(f"response {status} missing for {method.upper()} {path}")
        for status, properties in item.get("response_properties", {}).items():
            response = responses.get(str(status), {})
            schema = _resolve_local_ref(document, _schema_for_media(response.get("content", {})))
            missing = set(properties) - set(schema.get("properties", {}))
            if missing:
                errors.append(f"response properties missing for {method.upper()} {path} {status}: {sorted(missing)}")
            required = item.get("response_required", {}).get(str(status), ())
            missing_required = set(required) - set(schema.get("required", ()))
            if missing_required:
                errors.append(f"response required fields missing for {method.upper()} {path} {status}: {sorted(missing_required)}")
        if item.get("security_required"):
            secure, reason = _effective_security(document, operation)
            if not secure:
                errors.append(f"authentication not established for {method.upper()} {path}: {reason}")
    return errors


class OpenApiContractTests(unittest.TestCase):
    def test_valid_fixture(self):
        schema = {
            "openapi": "3.1.0",
            "components": {"securitySchemes": {"ApiKeyAuth": {"type": "apiKey", "in": "header", "name": "X-API-Key"}}},
            "security": [{"ApiKeyAuth": []}],
            "paths": {
                "/jobs": {
                    "post": {
                        "requestBody": {
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {"model": {"type": "string"}},
                                        "required": ["model"],
                                    }
                                }
                            }
                        },
                        "responses": {
                            "202": {
                                "description": "accepted",
                                "content": {
                                    "application/json": {
                                        "schema": {
                                            "type": "object",
                                            "properties": {"job_id": {"type": "string"}},
                                            "required": ["job_id"],
                                        }
                                    }
                                },
                            },
                            "401": {"description": "unauthorized"},
                        },
                    }
                }
            },
        }
        contract = {
            "operations": [{
                "path": "/jobs", "method": "post", "request_schema": True,
                "request_properties": ["model"], "request_required": ["model"],
                "response_statuses": [202, 401],
                "response_properties": {"202": ["job_id"]},
                "response_required": {"202": ["job_id"]},
                "security_required": True,
            }]
        }
        self.assertEqual(validate_openapi(schema, contract), [])

    def test_local_component_references_are_resolved(self):
        schema = {
            "openapi": "3.1.0",
            "components": {"schemas": {
                "CreateJob": {"type": "object", "properties": {"model": {"type": "string"}},
                              "required": ["model"]},
                "Job": {"type": "object", "properties": {"job_id": {"type": "string"}},
                        "required": ["job_id"]},
            }},
            "paths": {"/jobs": {"post": {
                "requestBody": {"content": {"application/json": {
                    "schema": {"$ref": "#/components/schemas/CreateJob"}}}},
                "responses": {"202": {"content": {"application/json": {
                    "schema": {"$ref": "#/components/schemas/Job"}}}},
                },
            }}},
        }
        contract = {"operations": [{
            "path": "/jobs", "method": "post", "request_schema": True,
            "request_properties": ["model"], "request_required": ["model"],
            "response_statuses": [202], "response_properties": {"202": ["job_id"]},
            "response_required": {"202": ["job_id"]},
        }]}
        self.assertEqual(validate_openapi(schema, contract), [])

    def test_missing_path_schema_response_properties_and_auth_are_reported(self):
        schema = {"openapi": "3.1.0", "paths": {"/jobs": {"post": {"responses": {"202": {}}}}}}
        contract = {
            "operations": [{
                "path": "/jobs", "method": "post", "request_schema": True,
                "response_statuses": [202, 401],
                "response_properties": {"202": ["job_id"]}, "security_required": True,
            }]
        }
        self.assertEqual(len(validate_openapi(schema, contract)), 4)

    def test_operation_empty_security_overrides_global_security(self):
        schema = {
            "openapi": "3.1.0",
            "components": {"securitySchemes": {"ApiKeyAuth": {"type": "apiKey", "in": "header", "name": "X-API-Key"}}},
            "security": [{"ApiKeyAuth": []}],
            "paths": {"/jobs": {"post": {"security": [], "responses": {"202": {}}}}},
        }
        contract = {"operations": [{"path": "/jobs", "method": "post",
                                    "request_schema": False, "security_required": True}]}
        errors = validate_openapi(schema, contract)
        self.assertEqual(len(errors), 1)
        self.assertIn("explicitly empty", errors[0])

    def test_unknown_security_scheme_is_rejected(self):
        schema = {"openapi": "3.1.0", "security": [{"MissingScheme": []}],
                  "components": {"securitySchemes": {}},
                  "paths": {"/jobs": {"post": {"responses": {"202": {}}}}}}
        contract = {"operations": [{"path": "/jobs", "method": "post",
                                    "request_schema": False, "security_required": True}]}
        self.assertIn("undefined", validate_openapi(schema, contract)[0])

    def test_create_endpoint_does_not_imply_cancellation(self):
        schema = {"openapi": "3.1.0", "paths": {"/jobs": {"post": {"responses": {"202": {}}}}}}
        contract = {
            "operations": [{
                "path": "/jobs", "method": "post", "request_schema": False,
                "response_statuses": [202], "security_required": False,
            }]
        }
        self.assertEqual(validate_openapi(schema, contract), [])
