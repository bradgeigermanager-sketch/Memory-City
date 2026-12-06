    def train(self, correct: bool, sleep: bool = False, therapy: bool = False):
        """
        Train adapter: EMDR / Testing / Spacing / Suggestion.
        Correct: Quality ↑. Incorrect: Quality ↓, Strength ↑ (false strengthens).
        FIXED in v3.2 (Part 8):
          - Normal correct training: +0.05
          - Therapy (EMDR) per trial: +0.02 (was +0.12 too fast in v2.1)
          - Sleep consolidates: x1.5 gain if slept after session
        In Q4, we call train() 5 times per session (5 trials) = +0.10/session.
        6 sessions = +0.60 total. 0.20 -> 0.80. Realistic.
        """
        if correct:
            if therapy:
                gain = 0.02  # EMDR per trial — FIXED, was 0.12
            else:
                gain = 0.05  # Normal correct training
            if sleep:
                gain *= 1.5  # Sleep consolidates
            self.quality = min(0.98, self.quality + gain)
            self.history.append((True, sleep, therapy))
        else:
            self.quality = max(0.10, self.quality - 0.03)
            self.strength = min(0.98, self.strength + 0.05)
            self.history.append((False, sleep, therapy))
        return self