"""
chemical/synapse.py — S1A Synapse
Repo: CogMem (synapse maintenance) + MINERVA 2 (trace = synapse pattern)
Stage: S3 Stage 3 Welding
"""

from dataclasses import dataclass
import math

@dataclass
class Synapse:
    """One synapse: AMPA count = strength."""
    ampa_count: float = 10.0  # More AMPA = stronger
    nmda_open: bool = False
    ca2: float = 0.0
    tagged: bool = False  # Synaptic Tagging
    protein_available: float = 30.0

    @property
    def strength(self) -> float:
        return self.ampa_count / 10.0

def weld(synapse: Synapse, glutamate: float, depolarization: float, dopamine: float = 50.0) -> Synapse:
    """
    S3 Stage 3 Welding: Glutamate -> AMPA -> NMDA -> Ca2+ -> CaMKII -> AMPA Insertion
    Returns updated synapse.
    Hebbian: Only welds if pre + post fire together.
    """
    # AMPA opens if glutamate present
    if glutamate < 10:
        return synapse  # No signal, no weld

    # NMDA opens only if glutamate + depolarization (coincidence detector)
    if glutamate > 20 and depolarization > 0.5:
        synapse.nmda_open = True
        # Ca2+ influx proportional to glutamate + depolarization
        synapse.ca2 = min(100, glutamate * 0.8 + depolarization * 20)
        # CaMKII -> More AMPA, scaled by Dopamine (Loop 1)
        # Dopamine 50 -> x1.0, Dopamine 80 -> x1.6, Dopamine 30 -> x0.6
        dopamine_mult = max(0.2, dopamine / 50.0)
        ampa_gain = (synapse.ca2 / 100.0) * 5.0 * dopamine_mult
        synapse.ampa_count += ampa_gain
        synapse.tagged = True
        # Tag for protein if Ca2+ high enough
        if synapse.ca2 > 60:
            synapse.tagged = True
    else:
        synapse.nmda_open = False
        synapse.ca2 = 0.0
    return synapse

def LTD(synapse: Synapse) -> Synapse:
    """Long-Term Depression: Weakening — AMPA removed."""
    synapse.ampa_count = max(1.0, synapse.ampa_count - 2.0)
    synapse.tagged = False
    return synapse

def late_ltp(synapse: Synapse, protein: float, slept: bool) -> Synapse:
    """
    S3 Stage 4: Early LTP -> Late LTP if Protein + Sleep.
    If no protein/sleep, Early LTP decays.
    """
    if synapse.tagged and protein >= 20 and slept:
        # Late LTP: Permanent — AMPA stabilized
        synapse.ampa_count = synapse.ampa_count  # Keep gain
        synapse.protein_available = protein - 20
    elif synapse.tagged:
        # No protein/sleep -> Decay
        synapse.ampa_count = max(1.0, synapse.ampa_count * 0.7)
    return synapse