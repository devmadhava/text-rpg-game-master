KNOWLEDGE_FACT_SCHEMA = {

    "fact_type": {

        "dynamic": True,

        "rules": [
            "must_be_semantically_meaningful",
            "must_be_snake_case"
        ]
    },

    "canonical_truth": {
        "type": str
    },

    "visibility_state": {

        "allowed_values": [

            "private",
            "party",
            "local",
            "regional",
            "public",
            "secret",
            "forbidden"
        ]
    },

    "origin_event_id": {

        "references":
            "events.id"
    },

    "created_day": {
        "type": int
    },

    "metadata_json": {

        "dynamic_sections": {

            "political": {
                "dynamic_keys": True
            },

            "social": {
                "dynamic_keys": True
            },

            "historical": {
                "dynamic_keys": True
            },

            "magical": {
                "dynamic_keys": True
            },

            "religious": {
                "dynamic_keys": True
            },

            "environmental": {
                "dynamic_keys": True
            },

            "custom": {
                "dynamic_keys": True
            }
        }
    }
}