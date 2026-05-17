EVENT_CORRECTION_SCHEMA = {

    "allowed_correction_categories": [

        "dialogue_clarification",
        "timeline_clarification",
        "location_clarification",
        "identity_clarification",
        "visibility_clarification",
        "summary_improvement",
        "missing_context_addition",
        "knowledge_scope_fix",

        # SOFT narrative reinterpretation
        "emotional_interpretation_adjustment"
    ],

    "forbidden_correction_categories": [

        "inventory_rewrite",
        "major_relationship_reversal",
        "death_reversal",
        "economic_rewrite",
        "combat_outcome_rewrite",
        "political_outcome_rewrite",
        "major_world_state_rewrite",

        "retroactive_power_scaling",

        "hard_character_personality_replacement"
    ],

    "validation_rules": [

        "must_preserve_original_event_existence",

        "must_not_break_timeline_consistency",

        "must_not_break_entity_state_consistency",

        "must_not_break_relationship_consistency",

        "must_not_invalidate_following_events",

        "must_have_semantic_reason"
    ],

    "reason_schema": {

        "summary": str,

        "correction_category": str,

        "requested_by": str,

        "confidence": int,

        "requires_manual_approval": bool
    }
}