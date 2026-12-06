# OLD (Part 7 hack — DELETE this):
#            for trial in range(5):
#                self.safety_adapter.train(correct=True, therapy=True)
#                self.safety_adapter.quality = max(0.10, self.safety_adapter.quality - 0.10)

# NEW (Part 8 clean — USE this):
            for trial in range(5):
                self.safety_adapter.train(correct=True, therapy=True)  # +0.02 per trial, FIXED