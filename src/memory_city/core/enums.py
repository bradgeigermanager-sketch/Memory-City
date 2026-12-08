from enum import Enum


class EngramStatus(str, Enum):
    ACTIVE = "active"
    UNDER_REVIEW = "under_review"
    DISPUTED = "disputed"
    SUPERSEDED = "superseded"
    ARCHIVED = "archived"


class SourceType(str, Enum):
    DIRECT_OBSERVATION = "direct_observation"
    SENSOR = "sensor"
    DOCUMENT = "document"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    HUMAN_REPORT = "human_report"
    MACHINE_GENERATED = "machine_generated"
    INFERENCE = "inference"
    RECONSTRUCTION = "reconstruction"
    IMAGINED = "imagined"
    DREAM = "dream"
    UNKNOWN = "unknown"


class VerificationStatus(str, Enum):
    UNKNOWN = "unknown"
    UNVERIFIED = "unverified"
    PARTIALLY_VERIFIED = "partially_verified"
    VERIFIED = "verified"
    DISPUTED = "disputed"
    FALSIFIED = "falsified"
    NOT_APPLICABLE = "not_applicable"


class AccuracyScoreType(str, Enum):
    ESTIMATED_PROBABILITY = "estimated_probability"
    RUBRIC_NORMALIZED = "rubric_normalized"
    EXPERT_RATING_NORMALIZED = "expert_rating_normalized"
    EMPIRICAL_PROPORTION = "empirical_proportion"


class RetrievalScoreType(str, Enum):
    SIMILARITY = "similarity"
    DISTANCE = "distance"
    RANK = "rank"
    LOGIT = "logit"
    PROBABILITY = "probability"
    MODEL_SPECIFIC = "model_specific"


class MemoryEventType(str, Enum):
    CREATED = "created"
    ENCODED = "encoded"
    RETRIEVED = "retrieved"
    RECONSTRUCTED = "reconstructed"
    REINTERPRETED = "reinterpreted"
    VERIFIED = "verified"
    DISPUTED = "disputed"
    CORRECTED = "corrected"
    CONSOLIDATED = "consolidated"
    RECONSOLIDATED = "reconsolidated"
    SUPERSEDED = "superseded"
    ARCHIVED = "archived"


class RelationshipType(str, Enum):
    SUPPORTS = "supports"
    CONTRADICTS = "contradicts"
    DERIVED_FROM = "derived_from"
    SAME_EVENT_AS = "same_event_as"
    SIMILAR_TO = "similar_to"
    CAUSED_BY = "caused_by"
    PART_OF = "part_of"
    SUPERSEDES = "supersedes"
    REINTERPRETS = "reinterprets"
    CORROBORATES = "corroborates"
    COMPETES_WITH = "competes_with"


class SourceRelationshipType(str, Enum):
    DERIVED_FROM = "derived_from"
    COPIES = "copies"
    QUOTES = "quotes"
    SUMMARIZES = "summarizes"
    TRANSLATES = "translates"
    MIRRORS = "mirrors"
    INDEPENDENT_OF = "independent_of"
    RELATED = "related"
