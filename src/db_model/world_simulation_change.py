WORLD_SIMULATION_SCHEMA = {

    "simulation_type": {

        "dynamic": True,

        "rules": [
            "must_be_semantically_meaningful",
            "must_be_snake_case"
        ]
    },

    "target_entity_id": {

        "references":
            "entities.id"
    },

    "changes": {

        "dynamic_sections": {

            "economic": {
                "dynamic_keys": True
            },

            "inventory": {
                "dynamic_keys": True
            },

            "political": {
                "dynamic_keys": True
            },

            "ecological": {
                "dynamic_keys": True
            },

            "social": {
                "dynamic_keys": True
            },

            "relationship": {
                "dynamic_keys": True
            },

            "travel": {
                "dynamic_keys": True
            },

            "magical": {
                "dynamic_keys": True
            },

            "health": {
                "dynamic_keys": True
            },

            "custom": {
                "dynamic_keys": True
            }
        },

        "value_schema": {

            "before": "any",

            "after": "any",

            "delta": "optional",

            "confidence": "0_to_100"
        }
    },

    "reason": {
        "type": str
    },

    "applied_day": {
        "type": int
    },

    "metadata_json": {

        "dynamic_keys": True
    }
}