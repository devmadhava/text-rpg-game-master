from db_model.entity import ENTITY_SCHEMAS
from db_model.event import EVENT_SCHEMA
from db_model.event_effect import EVENT_EFFECT_SCHEMA
from db_model.event_correction import EVENT_CORRECTION_SCHEMA
from db_model.relationships import RELATIONSHIP_SCHEMA
from db_model.relationships_history import (
    RELATIONSHIP_HISTORY_SCHEMA
)
from db_model.knowledge_fact import (
    KNOWLEDGE_FACT_SCHEMA
)
from db_model.knowledge_state import (
    KNOWLEDGE_STATE_SCHEMA
)
from db_model.timelines import TIMELINE_SCHEMA
from db_model.world_simulation_change import (
    WORLD_SIMULATION_SCHEMA
)


def load_all_schemas():
    return {
        "ENTITY_SCHEMAS": ENTITY_SCHEMAS,
        "EVENT_SCHEMA": EVENT_SCHEMA,
        "EVENT_EFFECT_SCHEMA": EVENT_EFFECT_SCHEMA,
        "EVENT_CORRECTION_SCHEMA": (
            EVENT_CORRECTION_SCHEMA
        ),
        "RELATIONSHIP_SCHEMA": (
            RELATIONSHIP_SCHEMA
        ),
        "RELATIONSHIP_HISTORY_SCHEMA": (
            RELATIONSHIP_HISTORY_SCHEMA
        ),
        "KNOWLEDGE_FACT_SCHEMA": (
            KNOWLEDGE_FACT_SCHEMA
        ),
        "KNOWLEDGE_STATE_SCHEMA": (
            KNOWLEDGE_STATE_SCHEMA
        ),
        "TIMELINE_SCHEMA": (
            TIMELINE_SCHEMA
        ),
        "WORLD_SIMULATION_SCHEMA": (
            WORLD_SIMULATION_SCHEMA
        )
    }
