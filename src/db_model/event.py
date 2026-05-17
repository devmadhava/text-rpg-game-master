EVENT_SCHEMA = {

    "event_type": {

        "dynamic": True,

        "rules": [
            "must_be_semantically_meaningful",
            "must_be_snake_case",
            "must_not_duplicate_existing_event_meaning"
        ]
    },

    "day": {
        "references":
            "timeline.day"
    },

    "location_id": {

        "references":
            "entities.id",

        "allowed_entity_types": [
            "place"
        ]
    },

    "participants": {

        "dynamic_list": True,

        "references":
            "entities.id"
    },

    "visibility": {

        "allowed_values": [
            "private",
            "party",
            "local",
            "regional",
            "public",
            "secret"
        ]
    },

    "event_data": {

        "dynamic_sections": {

            "emotional": {
                "dynamic_keys": True
            },

            "political": {
                "dynamic_keys": True
            },

            "combat": {
                "dynamic_keys": True
            },

            "social": {
                "dynamic_keys": True
            },

            "magical": {
                "dynamic_keys": True
            },

            "environmental": {
                "dynamic_keys": True
            },

            "inventory": {
                "dynamic_keys": True
            },

            "dialogue": {
                "dynamic_keys": True
            },

            "knowledge": {
                "dynamic_keys": True
            },

            "custom": {
                "dynamic_keys": True
            }
        }
    },

    "metadata_json": {

        "dynamic_keys": True
    }
}