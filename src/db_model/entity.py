ENTITY_SCHEMAS = {

    # =====================================================
    # CHARACTER
    # =====================================================

    "character": {

        "core_data": {
            "race": str,
            "species": str,
            "gender": str,
            "age": int,

            "class": str,
            "subclass": str,

            "roles": list,

            "birthplace": str,
            "nationality": str,

            "physical_traits": dict,
            "base_personality": dict,

            "mana_affinity": list,
            "languages": list,

            "permanent_traits": list,
            "permanent_conditions": list,

            "titles": list,

            "inventory_tracking": str
        },

        "current_state": {
            "status": dict,
            "emotions": dict,
            "inventory": dict,
            "conditions": dict,
            "knowledge": dict,
            "location": dict,
            "active_effects": dict,
            "goals": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": True,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # PLACE
    # =====================================================

    "place": {

        "core_data": {
            "place_type": str,
            "region": str,
            "construction_style": str,
            "size": str,
            "climate": str,

            "permanent_features": list,
            "connected_places": list
        },

        "current_state": {
            "atmosphere": dict,
            "active_npcs": list,
            "rumors": list,
            "events": list,
            "supplies": dict,
            "security": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # ITEM
    # =====================================================

    "item": {

        "core_data": {
            "item_type": str,
            "rarity": str,
            "material": str,
            "creator": str,

            "base_properties": dict,
            "permanent_effects": list,

            "weight": int
        },

        "current_state": {
            "ownership": dict,
            "durability": dict,
            "active_effects": dict,
            "location": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": False,
            "simulation": False
        }
    },

    # =====================================================
    # CURSE
    # =====================================================

    "curse": {

        "core_data": {
            "curse_type": str,
            "origin": str,

            "known_effects": list,
            "spread_method": str,

            "permanent_traits": list,

            "risk_level": str,
            "family": str
        },

        "current_state": {
            "evolution": dict,
            "active_symptoms": dict,
            "known_hosts": list,
            "knowledge": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # SPECIES
    # =====================================================

    "species": {

        "core_data": {
            "classification": str,
            "origin": str,

            "intelligence_level": str,
            "diet": list,

            "lifespan": str,

            "physical_traits": dict,
            "biological_traits": dict,

            "mana_affinity": list,
            "known_variants": list,

            "permanent_abilities": list,
            "weaknesses": list,

            "habitats": list,
            "temperament": str
        },

        "current_state": {
            "population_status": dict,
            "known_regions": list,
            "mutation_activity": dict,
            "current_threat_level": dict,
            "knowledge": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # FLORA
    # =====================================================

    "flora": {

        "core_data": {
            "flora_type": str,
            "rarity": str,
            "origin_region": str,

            "growth_conditions": dict,
            "harvest_methods": dict,

            "alchemy_properties": dict,
            "medical_properties": dict,

            "mana_affinity": list,
            "toxicity": dict,

            "seasonality": dict,
            "permanent_effects": list
        },

        "current_state": {
            "growth_state": dict,
            "available_regions": list,
            "market_value": dict,
            "known_uses": dict,
            "active_mutations": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # MATERIAL
    # =====================================================

    "material": {

        "core_data": {
            "material_type": str,
            "rarity": str,
            "origin": str,

            "physical_properties": dict,
            "magical_properties": dict,

            "crafting_uses": list,
            "conductivity": dict,

            "durability_rating": dict,
            "weight_class": str,

            "known_artifacts": list
        },

        "current_state": {
            "market_status": dict,
            "known_sources": list,
            "active_shortages": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # MAGIC
    # =====================================================

    "magic": {

        "core_data": {
            "magic_type": str,
            "school": str,
            "origin": str,

            "mana_requirements": dict,
            "casting_requirements": dict,

            "known_effects": list,
            "risk_level": str,

            "affinities": list,
            "weaknesses": list,

            "usage_rules": dict,
            "forbidden_status": dict
        },

        "current_state": {
            "known_users": list,
            "active_instances": list,
            "current_stability": dict,
            "knowledge": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # ORGANIZATION
    # =====================================================

    "organization": {

        "core_data": {
            "organization_type": str,

            "founder": str,
            "founding_year": int,

            "headquarters": str,
            "purpose": str,

            "hierarchy_structure": dict,
            "official_beliefs": list,

            "known_branches": list,

            "permanent_allies": list,
            "permanent_enemies": list
        },

        "current_state": {
            "staff": dict,
            "operations": dict,
            "security": dict,
            "resources": dict,
            "knowledge": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": True,
            "knowledge": True,
            "simulation": True
        }
    },

    # =====================================================
    # CONCEPT
    # =====================================================

    "concept": {

        "core_data": {
            "concept_type": str,

            "origin": str,

            "core_beliefs": list,
            "symbols": list,

            "associated_entities": list,

            "cultural_impact": dict,

            "taboos": list,
            "rituals": list,

            "historical_significance": dict
        },

        "current_state": {
            "current_followers": dict,
            "regional_influence": dict,
            "active_conflicts": dict,
            "knowledge": dict,
            "simulation": dict,
            "custom": dict
        },

        "systems": {
            "relationships": True,
            "inventory": False,
            "knowledge": True,
            "simulation": True
        }
    }
}

# entity_flora = {
#     "core_data": {
#         "id": "",
#         "flora_type": "",  # herb, flower, tree, fungus
#         "rarity": "",
#         "origin_region": "",
#
#         "growth_conditions": {},
#         "harvest_methods": {},
#
#         "alchemy_properties": {},
#         "medical_properties": {},
#
#         "mana_affinity": [],
#         "toxicity": {},
#
#         "seasonality": {},
#         "permanent_effects": []
#     },
#     "current_state": {
#         "growth_state": {},
#         "available_regions": [],
#         "market_value": {},
#         "known_uses": {},
#         "active_mutations": {},
#         "simulation": {},
#         "custom": {}
#     }
# }
#
# entity_material = {
#     "core_data": {
#         "id": "",
#         "material_type": "",  # metal, wood, crystal, fabric
#         "rarity": "",
#         "origin": "",
#
#         "physical_properties": {},
#         "magical_properties": {},
#
#         "crafting_uses": [],
#         "conductivity": {},
#
#         "durability_rating": {},
#         "weight_class": "",
#
#         "known_artifacts": []
#     },
#     "current_state": {
#         "market_status": {},
#         "known_sources": [],
#         "active_shortages": {},
#         "simulation": {},
#         "custom": {}
#     }
# }
#
# entity_magic = {
#     "core_data": {
#         "id": "",
#         "magic_type": "",  # spell, school, ritual, technique
#         "school": "",
#         "origin": "",
#
#         "mana_requirements": {},
#         "casting_requirements": {},
#
#         "known_effects": [],
#         "risk_level": "",
#
#         "affinities": [],
#         "weaknesses": [],
#
#         "usage_rules": {},
#         "forbidden_status": {}
#     },
#     "current_state": {
#         "known_users": [],
#         "active_instances": [],
#         "current_stability": {},
#         "knowledge": {},
#         "simulation": {},
#         "custom": {}
#     }
# }
#
# entity_organization = {
#     "core_data": {
#         "id": "",
#         "organization_type": "",  # archive, academy, church, company
#         "founder": "",
#         "founding_year": 0,
#
#         "headquarters": "",
#         "purpose": "",
#
#         "hierarchy_structure": {},
#         "official_beliefs": [],
#
#         "known_branches": [],
#         "permanent_allies": [],
#         "permanent_enemies": []
#     },
#     "current_state": {
#         "staff": {},
#         "operations": {},
#         "security": {},
#         "resources": {},
#         "relationships": {},
#         "knowledge": {},
#         "simulation": {},
#         "custom": {}
#     }
# }
#
# entity_concept = {
#     "core_data": {
#         "id": "",
#         "concept_type": "",  # religion, philosophy, ideology, prophecy
#         "origin": "",
#
#         "core_beliefs": [],
#         "symbols": [],
#
#         "associated_entities": [],
#         "cultural_impact": {},
#
#         "taboos": [],
#         "rituals": [],
#
#         "historical_significance": {}
#     },
#     "current_state": {
#         "current_followers": {},
#         "regional_influence": {},
#         "active_conflicts": {},
#         "knowledge": {},
#         "simulation": {},
#         "custom": {}
#     }
# }
