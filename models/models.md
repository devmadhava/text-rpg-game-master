## entities

id
type
name
core_data JSONB
current_state JSONB
metadata JSONB
created_day

## events

id
day
location_id
event_type
summary
visibility
participants JSONB
event_data JSONB
created_at

## event_effects

id
event_id
target_entity_id
effect_type
changes JSONB

## relationships

id
source_entity
target_entity
relationship_type
current_state JSONB

## relationship_history

id
relationship_id
event_id
changes JSONB
day


## timelines

day
summary
major_events JSONB

## place_timelines

id
place_id
day
event_id
summary

## knowledge_states

id
owner_entity_id
subject_type
subject_id
knowledge_type
certainty
visibility
knowledge_data JSONB
created_by_event
day

## knowledge_facts

id
fact_type
canonical_truth
created_day
origin_event

## knowledge_distribution

id
knowledge_id
holder_entity
awareness_level
source
day_learned
visibility_scope
certainty
