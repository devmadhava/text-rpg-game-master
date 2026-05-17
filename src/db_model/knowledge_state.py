KNOWLEDGE_STATE_SCHEMA = {

    "knowledge_type": {

        "dynamic": True,

        "rules": [
            "must_be_semantically_meaningful",
            "must_be_snake_case"
        ]
    },

    "owner_entity_id": {

        "references":
            "entities.id"
    },

    "knowledge_fact_id": {

        "references":
            "knowledge_facts.id"
    },

    "certainty": {

        "type": int,

        "rules": [
            "0_to_100"
        ]
    },

    "visibility": {

        "allowed_values": [

            "private",
            "shared",
            "party",
            "public",
            "hidden"
        ]
    },

    "awareness_level": {

        "allowed_values": [

            "none",
            "heard_of",
            "partial",
            "suspected",
            "understood",
            "confirmed",
            "misunderstood"
        ]
    },

    "source": {
        "type": str
    },

    "knowledge_data": {

        "dynamic_sections": {

            "beliefs": {
                "dynamic_keys": True
            },

            "emotions": {
                "dynamic_keys": True
            },

            "suspicions": {
                "dynamic_keys": True
            },

            "interpretations": {
                "dynamic_keys": True
            },

            "memory": {
                "dynamic_keys": True
            },

            "custom": {
                "dynamic_keys": True
            }
        }
    },

    "created_by_event": {

        "references":
            "events.id"
    },

    "day": {
        "type": int
    }
}