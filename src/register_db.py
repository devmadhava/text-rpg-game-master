from sqlalchemy import (
    create_engine,
    Column,
    String,
    Integer,
    Boolean,
    Text,
    DateTime,
    ForeignKey,
    inspect,
    text
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

DATABASE_URL = "postgresql://postgres:admin@localhost:5432/rpg_memory"
SCHEMA_VERSION = 2

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# =========================================================
# ENTITIES
# =========================================================
# Universal world objects:
# - characters
# - places
# - factions
# - items
# - curses
# - organizations
# =========================================================


class Entity(Base):
    __tablename__ = "entities"

    id = Column(String, primary_key=True)

    entity_type = Column(String, nullable=False)
    name = Column(String, nullable=False)

    description = Column(Text)

    # Stable information
    core_data = Column(JSONB, default=dict)

    # Current evolving state
    current_state = Column(JSONB, default=dict)

    # Which systems apply to this entity
    systems = Column(JSONB, default=dict)

    # Additional flexible metadata
    metadata_json = Column(JSONB, default=dict)

    created_day = Column(Integer, default=1)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# EVENTS
# =========================================================
# Immutable canonical history.
# NEVER overwrite events.
# =========================================================


class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True)

    day = Column(Integer, nullable=False)

    event_type = Column(String, nullable=False)

    summary = Column(Text)

    location_id = Column(String, ForeignKey("entities.id"))

    visibility = Column(String, default="private")

    participants = Column(JSONB, default=list)

    event_data = Column(JSONB, default=dict)

    metadata_json = Column(JSONB, default=dict)

    immutable = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# EVENT EFFECTS
# =========================================================
# Tracks WHAT CHANGED because of an event.
# Events are history.
# Effects are consequences.
# =========================================================


class EventEffect(Base):
    __tablename__ = "event_effects"

    id = Column(String, primary_key=True)

    event_id = Column(String, ForeignKey("events.id"), nullable=False)

    target_entity_id = Column(
        String,
        ForeignKey("entities.id"),
        nullable=False,
    )

    effect_type = Column(String)

    changes = Column(JSONB, default=dict)

    reason = Column(JSONB, default=dict)

    confidence = Column(Integer, default=100)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# RELATIONSHIPS
# =========================================================
# Current state between any two entities.
# Example:
# Kemmy -> Ellania
# trust, affection, fear, comfort
# =========================================================


class Relationship(Base):
    __tablename__ = "relationships"

    id = Column(String, primary_key=True)

    source_entity_id = Column(
        String,
        ForeignKey("entities.id"),
        nullable=False,
    )

    target_entity_id = Column(
        String,
        ForeignKey("entities.id"),
        nullable=False,
    )

    relationship_type = Column(String)

    current_state = Column(JSONB, default=dict)

    metadata_json = Column(JSONB, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# RELATIONSHIP HISTORY
# =========================================================
# Tracks how relationships evolved over time.
# =========================================================


class RelationshipHistory(Base):
    __tablename__ = "relationship_history"

    id = Column(String, primary_key=True)

    relationship_id = Column(
        String,
        ForeignKey("relationships.id"),
        nullable=False,
    )

    event_id = Column(String, ForeignKey("events.id"))

    day = Column(Integer)

    changes = Column(JSONB, default=dict)

    reason = Column(JSONB, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# TIMELINES
# =========================================================
# Day-by-day campaign structure.
# =========================================================


class Timeline(Base):
    __tablename__ = "timelines"

    id = Column(String, primary_key=True)

    day = Column(Integer, nullable=False)

    summary = Column(Text)

    event_ids = Column(JSONB, default=list)

    metadata_json = Column(JSONB, default=dict)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# =========================================================
# KNOWLEDGE FACTS
# =========================================================
# Shared information objects.
# Example:
# "Kemmy is Hare Hart"
# =========================================================


class KnowledgeFact(Base):
    __tablename__ = "knowledge_facts"

    id = Column(String, primary_key=True)

    fact_type = Column(String)

    canonical_truth = Column(Text)

    visibility_state = Column(String, default="private")

    origin_event_id = Column(String, ForeignKey("events.id"))

    metadata_json = Column(JSONB, default=dict)

    created_day = Column(Integer)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# KNOWLEDGE STATES
# =========================================================
# What each entity knows/believes.
# Subjective understanding.
# =========================================================


class KnowledgeState(Base):
    __tablename__ = "knowledge_states"

    id = Column(String, primary_key=True)

    owner_entity_id = Column(
        String,
        ForeignKey("entities.id"),
        nullable=False,
    )

    knowledge_fact_id = Column(
        String,
        ForeignKey("knowledge_facts.id"),
        nullable=False,
    )

    knowledge_type = Column(String)

    certainty = Column(Integer, default=100)

    visibility = Column(String, default="private")

    awareness_level = Column(String, default="partial")

    source = Column(String)

    knowledge_data = Column(JSONB, default=dict)

    created_by_event = Column(String, ForeignKey("events.id"))

    day = Column(Integer)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# EVENT CORRECTIONS
# =========================================================
# NEVER overwrite canonical events.
# Store corrections separately.
# =========================================================


class EventCorrection(Base):
    __tablename__ = "event_corrections"

    id = Column(String, primary_key=True)

    target_event_id = Column(
        String,
        ForeignKey("events.id"),
        nullable=False,
    )

    previous_data = Column(JSONB, default=dict)

    corrected_data = Column(JSONB, default=dict)

    reason = Column(Text)

    approved = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# WORLD SIMULATION CHANGES
# =========================================================
# Passive background simulation.
# Example:
# Lyra withdrew gold while off-screen.
# =========================================================


class WorldSimulationChange(Base):
    __tablename__ = "world_simulation_changes"

    id = Column(String, primary_key=True)

    target_entity_id = Column(
        String,
        ForeignKey("entities.id"),
        nullable=False,
    )

    simulation_type = Column(String)

    changes = Column(JSONB, default=dict)

    reason = Column(Text)

    applied_day = Column(Integer)

    metadata_json = Column(JSONB, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


# =========================================================
# SYSTEM META DATA
# =========================================================

class SystemMetadata(Base):
    __tablename__ = "system_metadata"

    key = Column(String, primary_key=True)
    value = Column(String)


# =========================================================
# INITIAL DATABASE SETUP
# =========================================================

def initialize_database():
    print("Initializing database...")

    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    session.add(
        SystemMetadata(
            key="db_initialized",
            value="true"
        )
    )

    session.add(
        SystemMetadata(
            key="schema_version",
            value=str(SCHEMA_VERSION)
        )
    )

    session.commit()
    session.close()

    print("Database initialized successfully.")


# =========================================================
# GET CURRENT DB SCHEMA VERSION
# =========================================================

def get_db_schema_version(session):
    version_entry = (
        session.query(SystemMetadata)
        .filter_by(key="schema_version")
        .first()
    )

    if not version_entry:
        return 0

    return int(version_entry.value)


# =========================================================
# RUN MIGRATIONS
# =========================================================
def run_migrations(
        session,
        current_version,
        target_version
):
    print(
        f"Running migrations "
        f"from v{current_version} "
        f"to v{target_version}"
    )

    # =====================================================
    # V2 MIGRATION
    # =====================================================

    if current_version < 2 <= target_version:
        print("Running migration v2...")

        # Create any missing tables first
        Base.metadata.create_all(bind=engine)

        # Example:
        # remove old column
        session.execute(text("""
            ALTER TABLE timelines DROP COLUMN IF EXISTS major_events;
        """))

        # Example:
        # add new column
        session.execute(text("""
            ALTER TABLE timelines ADD COLUMN IF NOT EXISTS event_ids JSONB DEFAULT '[]';
        """))

        # Example:
        # drop place_timelines table
        session.execute(text("""
            DROP TABLE IF EXISTS place_timelines;
        """))

        session.commit()

    # =====================================================
    # UPDATE SCHEMA VERSION
    # =====================================================

    version_entry = (
        session.query(SystemMetadata)
        .filter_by(key="schema_version")
        .first()
    )

    version_entry.value = str(target_version)

    session.commit()

    print("Migration completed.")


# =========================================================
# REGISTER DATABASE
# =========================================================

def register_database():
    inspector = inspect(engine)

    existing_tables = inspector.get_table_names()

    # Fresh database
    if "system_metadata" not in existing_tables:
        initialize_database()
        return

    session = SessionLocal()

    db_schema_version = get_db_schema_version(session)

    # Run migrations if needed
    if db_schema_version < SCHEMA_VERSION:

        print(
            f"Database schema outdated. "
            f"DB=v{db_schema_version}, "
            f"CODE=v{SCHEMA_VERSION}"
        )

        run_migrations(
            session,
            db_schema_version,
            SCHEMA_VERSION
        )

    else:
        print("Database schema up to date.")

    session.close()


# =========================================================
# ENTRY
# =========================================================

if __name__ == "__main__":
    register_database()
