EVENT_EFFECT_SCHEMA = {

    "effect_category": [

        "emotional",
        "physical",
        "political",
        "ecological",
        "economic",
        "magical",
        "inventory",
        "knowledge",
        "social",
        "environmental"
    ],

    "dynamic_changes": {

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

            "evidence_type": str,

            "confidence": int
        }
    }
}