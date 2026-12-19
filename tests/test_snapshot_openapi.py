"""The committed snapshot drops prose but never schema field names."""

from scripts.snapshot_openapi import compact


def test_compact_drops_metadata_but_keeps_field_names():
    spec = {
        "paths": {
            "/v1/x": {
                "get": {
                    "summary": "S",
                    "description": "D",
                    "parameters": [
                        {
                            "name": "q",
                            "in": "query",
                            "description": "d",
                            "schema": {"type": "string", "example": "e"},
                        }
                    ],
                }
            }
        },
        "components": {
            "schemas": {
                "Thing": {
                    "description": "T",
                    "properties": {
                        "description": {"type": "string", "description": "doc"},
                        "summary": {"type": "string"},
                    },
                }
            }
        },
    }

    assert compact(spec) == {
        "paths": {
            "/v1/x": {
                "get": {
                    "parameters": [
                        {"name": "q", "in": "query", "schema": {"type": "string"}}
                    ]
                }
            }
        },
        "components": {
            "schemas": {
                "Thing": {
                    "properties": {
                        "description": {"type": "string"},
                        "summary": {"type": "string"},
                    }
                }
            }
        },
    }
