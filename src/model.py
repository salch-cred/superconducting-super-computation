import numpy as np
class JosephsonSpiker:
    def compute_phase(self, current, critical_current):
        return 1 if current > critical_current else 0