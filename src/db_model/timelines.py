TIMELINE_SCHEMA = {

    "day": {
        "type": int,
        "rules": [
            "must_be_positive",
            "shared_world_day"
        ]
    },

    "summary": {
        "type": str
    },

    "event_ids": {

        "type": list,

        "references":
            "events.id",

        "rules": [
            "events_should_belong_to_same_day",
            "events_should_not_duplicate"
        ]
    },

    "metadata_json": {

        "dynamic_keys": True
    }
}