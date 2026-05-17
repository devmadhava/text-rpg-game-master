RELATIONSHIP_HISTORY_SCHEMA = {

    "relationship_id":
        "references relationships.id",

    "event_id":
        "references events.id",

    "day":
        "timeline chronological day",

    "sequence":
        "order inside same day",

    "changes": {

        "dynamic_keys": True,

        "value_schema": {

            "before": "any",

            "after": "any",

            "delta": "optional",

            "confidence": "0_to_100"
        }
    },

    "reason": {

        "dynamic_keys": True,

        "value_schema": {

            "summary": str,

            "source_event_summary": str,

            "evidence_type": [
                "explicit",
                "implicit",
                "behavioral",
                "dialogue",
                "historical"
            ],

            "confidence": "0_to_100",

            "validation_rules": [

                "must_semantically_match_change",

                "must_not_contradict_event",

                "must_not_contradict_existing_relationship",

                "must_not_reverse_major_state_without_reason"
            ]
        }
    }
}
