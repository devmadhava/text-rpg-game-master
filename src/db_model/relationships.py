RELATIONSHIP_SCHEMA = {

    "allowed_categories": [

        "human_emotional",
        "social",
        "organizational",
        "political",
        "knowledge",
        "ownership",
        "location",
        "supernatural",
        "crafting",
        "historical"
    ],

    "dynamic_relationship_type": {

        "enabled": True,

        "rules": [
            "must_be_snake_case",
            "must_be_semantically_meaningful",
            "must_not_duplicate_existing_meaning"
        ]
    },

    "allowed_entity_pairs": {

        "human_emotional": {

            "sources": [
                "character"
            ],

            "targets": [
                "character"
            ]
        },

        "social": {

            "sources": [
                "character",
                "organization"
            ],

            "targets": [
                "character",
                "organization",
                "place"
            ]
        },

        "organizational": {

            "sources": [
                "character",
                "organization"
            ],

            "targets": [
                "organization"
            ]
        },

        "ownership": {

            "sources": [
                "character",
                "organization"
            ],

            "targets": [
                "item",
                "place"
            ]
        },

        "location": {

            "sources": [
                "character",
                "item"
            ],

            "targets": [
                "place"
            ]
        },

        "knowledge": {

            "sources": [
                "character",
                "organization"
            ],

            "targets": [
                "character",
                "event",
                "place",
                "concept"
            ]
        },

        "supernatural": {

            "sources": [
                "character",
                "curse",
                "magic"
            ],

            "targets": [
                "character",
                "place",
                "item",
                "magic",
                "curse"
            ]
        }
    },

    "dynamic_state": {

        "emotions": {
            "dynamic_keys": True,
            "value_type": int
        },

        "beliefs": {
            "dynamic_keys": True,
            "value_type": int
        },

        "social": {
            "dynamic_keys": True,
            "value_type": int
        },

        "political": {
            "dynamic_keys": True,
            "value_type": int
        },

        "conditions": {
            "dynamic_keys": True,
            "value_type": int
        },

        "metadata": {
            "dynamic_keys": True,
            "value_type": str
        }
    }
}